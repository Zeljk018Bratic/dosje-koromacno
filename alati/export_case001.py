# -*- coding: utf-8 -*-
"""
export_case001.py — izvoz CANON v2 -> Case #1 (Koromačno)
Outputi:
  docs/case001/case001_koromacno.json   (shema: metadata/entities/modules/semafor)
  docs/case001/ugovori_istra.csv        (ulaz za semafor_eojn.py)
Pokretanje:  python alati/export_case001.py
"""
import csv, json, re, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "docs" / "evidence" / "Evidence_Matrix_CANON_v2.csv"
OUTDIR = ROOT / "docs" / "case001"
OUTDIR.mkdir(parents=True, exist_ok=True)

HEX64 = re.compile(r"[0-9a-fA-F]{64}")

# --- E-ID-ovi koji čine Case #1 ---
CASE_IDS = [
 "E-003","E-014","E-015","E-026","E-030","E-038","E-042","E-043","E-044","E-045",
 "E-163","E-164","E-169","E-216","E-217","E-219","E-220","E-221",
 "E-332","E-333","E-334","E-335","E-336","E-337","E-338","E-339","E-340",
 "E-341","E-342","E-343","E-344","E-345","E-346","E-347","E-348","E-349","E-350",
]

# --- Kurirani financijski tokovi (contract rows za semafor) ---
# e_id, contract_id, authority, vendor, initial_value, annex_value, datum, dokazna_narav
CONTRACTS = [
 ("E-015","GA-101133120","CINEA / Europska komisija","Holcim (Hrvatska) d.o.o.",116926000,0,"2026-10-03","FAKT (CINEA registar)"),
 ("E-030","EEA-2023-363890","EEA and Norway Grants","Sekundar Usluge d.o.o.",1068624,0,"2023-04-27","FAKT (EEA registar)"),
 ("E-038","SEK-KAST-2025","Sekundar Usluge d.o.o.","Kaštijun d.o.o.",1600000,0,"2025-01-01","TVRDNJA (MO pismo; EOJN verifikacija OTVORENO)"),
 ("E-038","SEK-KAST-2026","Sekundar Usluge d.o.o.","Kaštijun d.o.o.",2000000,0,"2026-01-01","TVRDNJA (MO pismo; EOJN verifikacija OTVORENO)"),
 ("E-014","FZOEU-FAZA1","FZOEU","CE-ZA-R / CIAK / Saubermacher",8800000,0,"2026-10-03","FAKT (FZOEU)"),
 ("E-014","FZOEU-FAZA2","FZOEU","Holcim / Nexe",357500,0,"2026-10-03","FAKT (FZOEU)"),
 ("E-014","FZOEU-FOLIJA","FZOEU","(operater nerazriješen)",270000,0,"2026-10-03","FAKT (FZOEU)"),
]

def norm_row(r):
    """Popravlja pomak Status<->Dokazna_vrijednost (hash u krivom stupcu)."""
    st = (r.get("Status") or "").strip()
    dv = (r.get("Dokazna_vrijednost") or "").strip()
    if HEX64.fullmatch(st) and not HEX64.fullmatch(dv):
        r["Status"], r["Dokazna_vrijednost"] = dv, st
    return r

def load_matrix():
    with MATRIX.open(encoding="utf-8-sig", newline="") as f:
        rows = {r["ID"]: norm_row(r) for r in csv.DictReader(f)}
    missing = [i for i in CASE_IDS if i not in rows]
    if missing:
        print(f"[WARN] E-ID-ovi koji nisu u CSV-u (preskočeno): {', '.join(missing)}")
    return rows

# --- parsiranje EUR iznosi iz hrvatskog teksta opisa ---
FULL = re.compile(r"(\d{1,3}(?:\.\d{3})+(?:,\d+)?)\s*EUR")
ABBR = re.compile(r"(\d+(?:[.,]\d+)?)\s*(milijardi|mil\.|milijuna|mil\b)", re.I)

def extract_amounts(text):
    out = []
    for m in FULL.finditer(text or ""):
        out.append(float(m.group(1).replace(".", "").replace(",", ".")))
    for m in ABBR.finditer(text or ""):
        v = float(m.group(1).replace(",", "."))
        mult = 1e9 if "milijardi" in m.group(2).lower() else 1e6
        out.append(v * mult)
    return sorted(set(out), reverse=True)

def sha256(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest().upper()

def main():
    rows = load_matrix()

    # ---------- 1) ugovori_istra.csv ----------
    csv_out = OUTDIR / "ugovori_istra.csv"
    with csv_out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["contract_id","authority","vendor","initial_value",
                    "annex_value","cpv_or_date","e_id","dokazna_narav"])
        w.writerows(CONTRACTS)

    # ---------- 2) case001_koromacno.json ----------
    def get(i, col, default=""):
        return (rows.get(i, {}).get(col) or default).strip()

    def evidence_entry(i):
        return {
            "e_id": i,
            "tip": get(i, "Tip"),
            "institucija": get(i, "Institucija"),
            "klasa_urbroj": get(i, "KLASA_URBROJ"),
            "status": get(i, "Status"),
            "sha256": get(i, "Dokazna_vrijednost") if HEX64.fullmatch(get(i, "Dokazna_vrijednost")) else None,
            "lokacija": get(i, "Lokacija"),
            "veza": get(i, "Veza_na_dosje"),
        }

    case = {
      "case_metadata": {
        "case_id": "HR360-CASE-001",
        "name": "Dosje Koromačno (Holcim Hrvatska d.o.o.)",
        "location": "Koromačno, Općina Raša, Istarska županija",
        "status": "AKTIVAN",
        "generated": "2026-12-19",
        "source_matrix": "docs/evidence/Evidence_Matrix_CANON_v2.csv",
        "pilot_phase": "Istra 360 - Faza 1"
      },
      "entities": [
        {"name": "Holcim (Hrvatska) d.o.o.", "role": "Operater postrojenja", "risk_level": "VISOK"},
        {"name": "Sekundar Usluge d.o.o.", "role": "Povezani subjekt (većinsko vlasništvo po MO pismu)", "risk_level": "VISOK", "note": "TVRDNJA do verifikacije iz sudskog registra"},
        {"name": "Kaštijun d.o.o.", "role": "Ugovorni partner Sekundara", "risk_level": "SREDNJI"},
        {"name": "Općina Raša", "role": "Nadležna JLS (PPUO)", "risk_level": "NADZOR"},
        {"name": "MZOZT", "role": "Državne okolišne dozvole", "risk_level": "NADZOR"},
        {"name": "ZPUIŽ", "role": "Prostorno uređenje (županija)", "risk_level": "NADZOR"},
        {"name": "Istarska županija", "role": "Nadležna za Vanjski plan CZ (E-345/E-346)", "risk_level": "NADZOR"}
      ],
      "forensic_modules": {
        "environmental": {
          "iszz_station_id": 40,
          "cems_source": "nzzjziz.hr/mjerenje/cems/",
          "cems_raw_interval_min": 1,
          "cems_public_interval_min": 15,
          "alerts": [
            {"e_id": "E-335", "date": "2026-12-17", "max": {"CO_mg_m3": 13021.20, "NH3_mg_m3": 240.72, "TOC_mg_m3": 64.83},
             "status": "FAKT", "caveat": "mg/m3 != mg/Nm3; usporedba s GVE traži korekciju na normalne uvjete"},
            {"e_id": "E-334", "date": "2026-12-16", "max": {"CO_mg_m3": 5778.67, "NH3_mg_m3": 303.09, "TOC_mg_m3": 40.61},
             "status": "FAKT", "caveat": "isto"},
            {"e_id": "E-041", "period": "2026-10-07/11", "type": "nedostupnost polusatnih mjerenja", "status": "TVRDNJA+NEGATIVAN NALAZ ARHIVE"},
            {"e_id": "E-219", "type": "46 negativnih satnih očitanja NO2", "status": "FAKT (QA/QC)"},
            {"e_id": "E-220", "type": "17-satni sinkronizirani prekid svih kanala 24.10.2026.", "status": "FAKT (QA/QC)"}
          ]
        },
        "financial": {
          "eu_funding": [
            {"e_id": "E-015", "program": "CINEA / Innovation Fund", "grant_id": "101133120", "amount_eur": 116926000, "status": "FAKT"},
            {"e_id": "E-030", "program": "EEA Grants", "project_id": "2023/363890", "amount_eur": 1068624, "status": "FAKT"},
            {"e_id": "E-026", "program": "OLAF prijava (irregularities)", "amount_eur": 1068624, "status": "POSLANO"}
          ],
          "contracts_csv": "ugovori_istra.csv",
          "amounts_detected_in_matrix": [
            {"e_id": i, "amounts_eur": extract_amounts(get(i, "Opis"))}
            for i in CASE_IDS if extract_amounts(get(i, "Opis"))
          ]
        },
        "legal_administrative": {
          "zppi_requests_in_case": sum(1 for i in CASE_IDS if "ZPPI" in get(i, "Tip")),
          "key_documents": [evidence_entry(i) for i in ("E-342","E-343","E-350","E-340","E-341") if i in rows],
          "active_deadlines": [
            {"e_id": "E-345", "subject": "Vanjski plan CZ", "body": "Istarska županija", "deadline": "2027-01-02", "status": "OTVORENO"},
            {"e_id": "E-163", "subject": "ZPPI Civilna zaštita (29.11.2026.)", "body": "IŽ / Grad Labin / Ravnateljstvo CZ", "deadline": "istekao", "status": "OTVOREN"}
          ],
          "link_rot_watch": [
            {"e_id": "E-332", "note": "izvor 5portal id=60951 uklonjen; Wayback bez snimke; citat sekundaran"}
          ]
        }
      },
      "evidence_index": [evidence_entry(i) for i in CASE_IDS if i in rows],
      "semafor_status": {
        "overall": "ŽUTO",
        "reasons": [
          "CEMS: mg/m3 vs mg/Nm3 korekcija neprovedena (E-334/E-335)",
          "E-163 otvoren; IŽ rok ~02.01.2027.",
          "E-332 link-rot bez arhive",
          "E-038 ugovori Sekundar/Kaštijun bez EOJN verifikacije"
        ]
      }
    }

    json_out = OUTDIR / "case001_koromacno.json"
    json_out.write_text(json.dumps(case, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---------- 3) sažetak + hashovi ----------
    n = len(case["evidence_index"])
    print(f"[OK] {n} E-ID-ova u evidence_index; {len(CONTRACTS)} ugovornih redaka")
    print(f"[OK] {csv_out}  SHA256={sha256(csv_out)}")
    print(f"[OK] {json_out} SHA256={sha256(json_out)}")
    print("\n[SJEĆANJE] Benford zahtijeva n>=30 -> sa 7 redaka vraća None (po dizajnu).")
    print("Koromačno dokazuje digitalni trag + mrežu veza; za statistički semafor")
    print("treba puni EOJN izvoz za Istarsku županiju (slijedeći korak).")

if __name__ == "__main__":
    main()