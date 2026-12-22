# -*- coding: utf-8 -*-
"""fix_and_merge.py
1. Uklanja prazne retke iz Evidence_Matrix_CANON_v2.csv (uz zadržavanje zaglavlja)
2. Prenosi E-355..E-362 iz novi_E_ID_redovi.csv (ako postoji)
3. Dodaje E-363 (PPIZ čl. 151. FAKT) i E-364..E-367 (žalbe Povjereniku)
4. Validira da svaki redak ima točno 11 stupaca i nema duplikata ID-ova
"""
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "docs" / "evidence" / "Evidence_Matrix_CANON_v2.csv"
NOVI = ROOT / "docs" / "case001" / "novi_E_ID_redovi.csv"


def sha256_or_empty(rel_path: str) -> str:
    p = ROOT / rel_path
    if not p.exists():
        return ""
    return hashlib.sha256(p.read_bytes()).hexdigest().upper()


E363 = [
    "E-363",
    "2026-12-19",
    "",
    "Prostorni plan / Pravna osnova",
    "Istarska županija (PPIŽ)",
    "SN IŽ 14/2016, str. 124, čl. 151.",
    "FAKT (izvornik verificiran 22.12.2026.): čl. 151. st. 2. PPIŽ-a navodi da se energetska i materijalna oporaba otpada može provoditi u industrijskim postrojenjima uz ispunjenje zakonskih uvjeta; st. 3. navodi da se lokacije građevina za obradu/oporabu otpada određuju prostornim planovima uređenja gradova i općina. OTVORENO: pravna primjena na postojeće dozvole.",
    "docs/Prostorni-planovi/PPIZ_2016_procisceni.pdf",
    "FAKT (službeni glasilo, verificiran)",
    "E2A80F935815624F9A1F5543EF29C3A60C9FAEC848776D6D6FEBFF951F41658F",
    "E-342; E-350; E-353; E-360; E-361",
]

ZALBE = [
    [
        "E-364",
        "2026-12-22",
        "",
        "Žalba Povjereniku / QAL2-AST",
        "MZOZT",
        "HZ-2026-018",
        "Žalba zbog šutnje uprave na zahtjev od 15.11.2026. za QAL2 i AST izvješća AMS ispusta rotacijske peći Holcim Koromačno 2023.-2025. MZOZT potvrdio zaprimanje 2.12.2026., najavio produljenje 15 dana. Rok istekao 15.12.2026. bez odgovora. Poslano Povjerenici 22.12.2026.",
        "docs/Zalbe-Povjereniku/01_Podnesak_HZ-2026-018_REDAKTIRANO.pdf",
        "FAKT (dokaz slanja)",
        sha256_or_empty("docs/Zalbe-Povjereniku/01_Podnesak_HZ-2026-018_REDAKTIRANO.pdf"),
        "E-038; E-163; E-335",
    ],
    [
        "E-365",
        "2026-12-22",
        "",
        "Žalba Povjereniku / Dioksini-furani",
        "MZOZT",
        "HZ-2026-021",
        "Žalba zbog šutnje na zahtjev od 20.11.2026. za cjelovita laboratorijska izvješća mjerenja dioksina i furana (PCDD/PCDF) na ispustu Z1 Holcim Koromačno 2025.-2026. Rok 15 dana istekao 7.12.2026. bez odgovora. Poslano Povjerenici 22.12.2026.",
        "docs/Zalbe-Povjereniku/02_Podnesak_HZ-2026-021_REDAKTIRANO.pdf",
        "FAKT (dokaz slanja)",
        sha256_or_empty("docs/Zalbe-Povjereniku/02_Podnesak_HZ-2026-021_REDAKTIRANO.pdf"),
        "E-038; E-163; E-335",
    ],
    [
        "E-366",
        "2026-12-22",
        "",
        "Žalba Povjereniku / KOdeCO strateški status",
        "MINGO",
        "HZ-2026-022",
        "Žalba zbog šutnje na zahtjev od 28.11.2026. za odluku o uvrštenju KOdeCO na Listu strateških projekata, sporazum o pripremi 27.11.2025., tromjesečna izvješća Operativne skupine. Rok istekao 14./15.12.2026. bez odgovora. Poslano Povjerenici 22.12.2026.",
        "docs/Zalbe-Povjereniku/03_Podnesak_HZ-2026-022_REDAKTIRANO.pdf",
        "FAKT (dokaz slanja)",
        sha256_or_empty("docs/Zalbe-Povjereniku/03_Podnesak_HZ-2026-022_REDAKTIRANO.pdf"),
        "E-015; E-044; E-163",
    ],
    [
        "E-367",
        "2026-12-22",
        "",
        "Žalba Povjereniku / KOdeCO + V. izmjene PPUO",
        "Općina Raša",
        "HZ-2026-023",
        "Žalba zbog šutnje na zahtjev od 28.11.2026. za dopis MINGO o KOdeCO predstavljen vijećnicima 26.11.2026., posljednju verziju tekstualnih odredbi V. izmjena PPUO, izvješće o javnoj raspravi 10.8.-8.9.2026. Rok istekao 14./15.12.2026. bez odgovora. Poslano Povjerenici 22.12.2026.",
        "docs/Zalbe-Povjereniku/04_Podnesak_HZ-2026-023_REDAKTIRANO.pdf",
        "FAKT (dokaz slanja)",
        sha256_or_empty("docs/Zalbe-Povjereniku/04_Podnesak_HZ-2026-023_REDAKTIRANO.pdf"),
        "E-342; E-354; E-360",
    ],
]


def main() -> None:
    with CANON.open(encoding="utf-8-sig", newline="") as f:
        raw_rows = list(csv.reader(f))

    if not raw_rows:
        raise SystemExit("[STOP] CANON datoteka je prazna.")

    hdr = raw_rows[0]
    rows = [r for r in raw_rows[1:] if any(cell.strip() for cell in r)]
    removed_empty = (len(raw_rows) - 1) - len(rows)
    if removed_empty:
        print(f"[i] Uklonjeno praznih redaka: {removed_empty}")

    ids = {r[0].strip() for r in rows if r and r[0].strip().startswith("E-")}
    added = 0

    if NOVI.exists():
        with NOVI.open(encoding="utf-8-sig", newline="") as f:
            for r in csv.reader(f):
                if not r or not r[0].strip().startswith("E-"):
                    continue
                eid = r[0].strip()
                if eid in ids:
                    print(f"[skip] {eid} već postoji")
                    continue
                if len(r) != 11:
                    print(f"[!] {eid} ima {len(r)} stupaca -> preskočeno")
                    continue
                rows.append(r)
                ids.add(eid)
                added += 1
                print(f"[+] {eid}")

    for rec in [E363, *ZALBE]:
        eid = rec[0]
        if eid in ids:
            print(f"[skip] {eid} već postoji")
            continue
        rows.append(rec)
        ids.add(eid)
        added += 1
        print(f"[+] {eid}")

    bad = [(idx + 2, len(r)) for idx, r in enumerate(rows) if len(r) != 11]
    if bad:
        raise SystemExit(f"[STOP] Redci s pogrešnim brojem stupaca: {bad[:10]}")

    seen = []
    dups = []
    for r in rows:
        eid = r[0].strip()
        if eid in seen and eid not in dups:
            dups.append(eid)
        seen.append(eid)
    if dups:
        raise SystemExit(f"[STOP] Pronađeni duplikati ID-ova: {dups}")

    with CANON.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_ALL)
        writer.writerow(hdr)
        writer.writerows(rows)

    last_id = max(ids, key=lambda x: int(x.split("-")[1])) if ids else "N/A"
    print(f"[OK] Dodano {added} redaka | Ukupno: {len(rows)} | Zadnji: {last_id}")


if __name__ == "__main__":
    main()
