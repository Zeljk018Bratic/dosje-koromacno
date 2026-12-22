# -*- coding: utf-8 -*-
"""merge_novi_redovi.py — prijenos E-355.. iz novi_E_ID_redovi.csv u CANON
+ dodatak E-363 (PPIZ clanak 151) + validacija 11 stupaca.
Ne dira postojece retke; preskace ID-ove koji vec postoje.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "docs" / "evidence" / "Evidence_Matrix_CANON_v2.csv"
NOVI  = ROOT / "docs" / "case001" / "novi_E_ID_redovi.csv"

# E-363: PPIZ clanak 151. (FAKT, verificiran u izvorniku str.124)
E363 = ["E-363","2026-12-19","","Prostorni plan / Pravna osnova",
 "Istarska županija (PPIŽ)","SN IŽ 14/2016, str. 124, čl. 151.",
 "FAKT (izvornik preuzet i verificiran 22.12.2026.): čl. 151. st. 2. PPIŽ-a – energetska i materijalna oporaba otpada može se provoditi u industrijskim postrojenjima koja ispunjavaju zakonske uvjete; st. 3. – lokacije građevina za obradu/oporabu otpada određuju se u prostornim planovima uređenja gradova i općina. POSLJEDICA: PPIŽ izričito delegira određivanje lokacije na PPUO; središnje pitanje E-353 (po kojoj odredbi PPUO-a je Koromačno/I1 dobilo lokaciju za oporabu) dobiva županijsku podlogu – čl. 151. st. 3. ide U PRIPLOGU zahtjevu, ne protiv njega.",
 "docs/Prostorni-planovi/PPIZ_2016_procisceni.pdf",
 "FAKT (službeni glasilo, verificiran)",
 "E2A80F935815624F9A1F5543EF29C3A60C9FAEC848776D6D6FEBFF951F41658F",
 "E-342; E-350; E-353; E-360; E-361"]

def main():
    with CANON.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    hdr = rows[0]
    ids = {r[0] for r in rows if r and r[0].startswith("E-")}
    print(f"[i] CANON: {len(rows)-1} redaka, zadnji ID = {max(ids, key=lambda x:int(x[2:]))}")

    with NOVI.open(encoding="utf-8-sig", newline="") as f:
        new_rows = [r for r in csv.reader(f) if r and r[0].startswith("E-")]

    added = 0
    for r in new_rows:
        if r[0] in ids:
            print(f"[skip] {r[0]} već u CANON-u")
            continue
        if len(r) != 11:
            print(f"[GREŠKA] {r[0]} ima {len(r)} stupaca (očekivano 11) -> preskočeno")
            continue
        rows.append(r); ids.add(r[0]); added += 1
        print(f"[dodaj] {r[0]} <- {r[7][:60]}...")

    if "E-363" not in ids:
        rows.append(E363); added += 1
        print("[dodaj] E-363 <- PPIZ clanak 151. (FAKT)")
    else:
        print("[skip] E-363 već u CANON-u")

    bad = [(i, len(x)) for i, x in enumerate(rows) if len(x) != 11]
    if bad:
        print(f"[STOP] {len(bad)} redaka s krivim brojem stupaca: {bad[:5]}")
        return

    with CANON.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerows(rows)
    print(f"[OK] zapisano. dodano {added} redaka. ukupno {len(rows)-1}. svih 11 stupaca ✓")
    print(f"[OK] zadnji ID = {max(ids, key=lambda x:int(x[2:]))}")

if __name__ == "__main__":
    main()