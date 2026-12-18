"""Audit Evidence Matrix PDF hashes and synchronize the ZPPI workbook.

Run with the project Python environment that provides pandas and openpyxl:
    python alati/audit_sync_2026_12_02.py --hash-audit
    python alati/audit_sync_2026_12_02.py --sync-workbook

The workbook update is intentionally separate because the workbook must be
closed in LibreOffice/Excel before it is written.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
from datetime import date, datetime
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "docs/evidence/Evidence_Matrix_CANON_v2.csv"
WORKBOOK = ROOT / "docs/evidence/ZAJEDNIČKA EVIDENCIJA ZPPI ZAHTJEVA – HOLCIM ZDRAVLJE _ DOSJE KOROMAČNO.xlsx"
PDF_REF = re.compile(r"(?:(?:docs|evidence|artifacts|audio)/[^;\r\n]*?\.pdf)", re.IGNORECASE)
SHA256 = re.compile(r"^[0-9a-f]{64}$", re.IGNORECASE)
TARGET_EVIDENCE = {f"E-{number}" for number in range(173, 181)}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def audit_hashes(update_csv: bool) -> int:
    with MATRIX.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        fieldnames = reader.fieldnames or []

    checked = 0
    missing: list[tuple[str, str]] = []
    mismatches: list[tuple[str, str, str, str]] = []
    filled: list[tuple[str, str, str]] = []
    ambiguous: list[tuple[str, list[str]]] = []

    for row in rows:
        evidence_id = row.get("ID", "")
        refs = list(dict.fromkeys(match.strip() for match in PDF_REF.findall(row.get("Veza_na_dosje", ""))))
        existing: list[tuple[str, Path, str]] = []
        for ref in refs:
            path = ROOT / Path(ref.replace("/", "\\"))
            if not path.is_file():
                missing.append((evidence_id, ref))
                continue
            actual = sha256_file(path)
            checked += 1
            existing.append((ref, path, actual))

        if not existing:
            continue

        recorded = (row.get("Dokazna_vrijednost") or "").strip()
        if len(existing) == 1:
            ref, _, actual = existing[0]
            if SHA256.fullmatch(recorded):
                if recorded.upper() != actual:
                    mismatches.append((evidence_id, ref, recorded.upper(), actual))
            elif update_csv and (not recorded or "ČEKA_HASH" in recorded.upper()):
                row["Dokazna_vrijednost"] = actual
                filled.append((evidence_id, ref, actual))
        else:
            values = {item[2] for item in existing}
            if len(values) == 1:
                actual = next(iter(values))
                if SHA256.fullmatch(recorded):
                    if recorded.upper() != actual:
                        mismatches.append((evidence_id, "; ".join(item[0] for item in existing), recorded.upper(), actual))
                elif update_csv and (not recorded or "ČEKA_HASH" in recorded.upper()):
                    row["Dokazna_vrijednost"] = actual
                    filled.append((evidence_id, "; ".join(item[0] for item in existing), actual))
            else:
                ambiguous.append((evidence_id, [f"{ref} = {actual}" for ref, _, actual in existing]))

    if update_csv and filled:
        with MATRIX.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fieldnames, quoting=csv.QUOTE_ALL, lineterminator="\r\n")
            writer.writeheader()
            writer.writerows(rows)

    print(f"PDF files hashed: {checked}")
    print(f"CSV hashes filled: {len(filled)}")
    print(f"Hash mismatches: {len(mismatches)}")
    print(f"Missing local PDF references: {len(missing)}")
    print(f"Rows with multiple differing PDFs (one hash field): {len(ambiguous)}")
    for evidence_id, ref, expected, actual in mismatches:
        print(f"HASH MISMATCH | {evidence_id} | {ref} | CSV={expected} | ACTUAL={actual}")
    for evidence_id, ref in missing:
        print(f"CRITICAL ERROR — MISSING FILE | {evidence_id} | {ref}")
    for evidence_id, refs in ambiguous:
        print(f"AMBIGUOUS HASH FIELD | {evidence_id} | " + " | ".join(refs))
    for evidence_id in sorted(TARGET_EVIDENCE, key=lambda value: int(value[2:])):
        row = next((item for item in rows if item.get("ID") == evidence_id), None)
        print(f"TARGET {evidence_id} | SHA-256={row.get('Dokazna_vrijednost', '') if row else 'MISSING ROW'}")
    return checked


def _deadline(value: object) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if pd.isna(value):
        return None
    parsed = pd.to_datetime(value, errors="coerce")
    return None if pd.isna(parsed) else parsed.date()


def sync_workbook() -> None:
    # pandas is used for the requested source comparison and to read cached
    # formula results; openpyxl preserves the existing workbook and formatting.
    frames = pd.read_excel(WORKBOOK, sheet_name=None, engine="openpyxl")
    frame = frames["Glavna evidencija"]
    if not {"ID predmeta", "Status", "Datum isteka roka", "Poveznica na izvorni dokaz"}.issubset(frame.columns):
        raise ValueError("The Glavna evidencija sheet is missing one or more requested columns")

    workbook = load_workbook(WORKBOOK)
    sheet = workbook["Glavna evidencija"]
    headers = [cell.value for cell in sheet[1]]
    column = {name: headers.index(name) + 1 for name in headers if name}
    changed = []
    today_cutoff = date(2026, 12, 1)
    target_status = "Rok istekao 01.12.2026. - Pripremljena žalba Povjereniku"
    answered = {"odgovoreno", "žalba podnesena"}

    for position, row in frame.iterrows():
        case_id = str(row.get("ID predmeta", "")).strip()
        if not case_id or case_id.lower() == "nan":
            continue
        excel_row = position + 2
        status = str(row.get("Status", "")).strip()
        deadline = _deadline(row.get("Datum isteka roka"))
        if deadline and deadline <= today_cutoff and status.casefold() not in answered:
            new_status = target_status if case_id == "HZ-2026-014" else "PREŠUTNO ODBIJENO / HITNO"
            if status != new_status:
                sheet.cell(excel_row, column["Status"]).value = new_status
                changed.append((case_id, status, new_status, deadline.isoformat()))
        elif case_id == "HZ-2026-014" and status != target_status:
            sheet.cell(excel_row, column["Status"]).value = target_status
            changed.append((case_id, status, target_status, deadline.isoformat() if deadline else "deadline unavailable"))

    # The canonical CSV has a hash column but is not a ZPPI register. The script
    # does not infer a ZPPI ID-to-evidence mapping where the source does not name it.
    # It places a hash in the workbook only when a matrix row explicitly contains
    # the corresponding HZ identifier and a valid SHA-256 value.
    with MATRIX.open("r", encoding="utf-8-sig", newline="") as stream:
        evidence_rows = list(csv.DictReader(stream))
    explicit_hashes: dict[str, tuple[str, str]] = {}
    for item in evidence_rows:
        source_text = " ".join(
            item.get(field, "") or ""
            for field in ("Opis", "Veza_na_dosje")
        )
        recorded_hash = (item.get("Dokazna_vrijednost") or "").strip()
        for case_id in re.findall(r"HZ-2026-\d{3}", source_text):
            if SHA256.fullmatch(recorded_hash):
                explicit_hashes[case_id] = (item.get("ID", ""), recorded_hash.upper())
    if "Dodatni dokaz" in column:
        for row_idx in range(2, sheet.max_row + 1):
            case_id = str(sheet.cell(row_idx, column["ID predmeta"]).value or "").strip()
            if case_id in explicit_hashes:
                evidence_id, digest = explicit_hashes[case_id]
                value = f"SHA-256 {digest} ({evidence_id})"
                if sheet.cell(row_idx, column["Dodatni dokaz"]).value != value:
                    sheet.cell(row_idx, column["Dodatni dokaz"]).value = value
                    changed.append((case_id, "Dodatni dokaz", value, "matrix-linked"))

    # openpyxl preserves formulas but does not calculate them. Tell Excel/Calc
    # to recalculate cached deadline values when the workbook is next opened.
    workbook.calculation.calcMode = "auto"
    workbook.calculation.fullCalcOnLoad = True
    workbook.calculation.forceFullCalc = True
    workbook.calculation.calcOnSave = True
    workbook.save(WORKBOOK)
    print(f"Workbook rows updated: {len(changed)}")
    for item in changed:
        print(" | ".join(item))
    print("Note: hashes were copied only for explicit HZ-2026-NNN mappings in the CSV.")


def sync_matrix_state() -> None:
    with MATRIX.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        fieldnames = reader.fieldnames or []
    changed = []
    for row in rows:
        evidence_id = row.get("ID", "")
        if evidence_id == "E-144":
            row["Status"] = "PREŠUTNO ODBIJENO / HITNO"
            note = "Rok istekao 01.12.2026. u 23:59; nacrt žalbe Povjereniku za informiranje pripremljen 02.12.2026."
            if note not in row.get("Opis", ""):
                row["Opis"] = f"{row.get('Opis', '').rstrip()} {note}"
            changed.append(evidence_id)
        elif evidence_id == "E-166":
            row["Veza_na_dosje"] = "docs/zppi_fzoeu/06 IZVJEŠĆE 1.PS -  NADZOR.pdf (= IZVJEŠĆE 1.PS NADZOR.pdf, duplikat)"
            changed.append(evidence_id)
        elif evidence_id == "E-176":
            row["Veza_na_dosje"] = "docs/Natura Histrica/01c Prilog 3 Odluka o započinjanju postupka ocjene o pottebi SPUO V. ID PPUO Raša.pdf"
            changed.append(evidence_id)
    with MATRIX.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames, quoting=csv.QUOTE_ALL, lineterminator="\r\n")
        writer.writeheader()
        writer.writerows(rows)
    print("Matrix rows synchronized:", ", ".join(changed))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--hash-audit", action="store_true", help="audit all local PDFs and fill missing matrix hashes")
    parser.add_argument("--sync-workbook", action="store_true", help="update expired request statuses in the workbook")
    args = parser.parse_args()
    if args.hash_audit:
        sync_matrix_state()
        audit_hashes(update_csv=True)
    if args.sync_workbook:
        sync_workbook()
    if not args.hash_audit and not args.sync_workbook:
        parser.error("choose --hash-audit or --sync-workbook")


if __name__ == "__main__":
    main()
