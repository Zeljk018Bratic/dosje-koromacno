# -*- coding: utf-8 -*-
"""fix_and_merge.py
1. Briše prazne retke iz CANON-a
2. Dodaje E-355..E-363 iz novi_E_ID_redovi.csv
3. Dodaje E-364..E-368 (žalbe Povjereniku + analiza PPUO)
4. Validira 11 stupaca
5. Zapisuje
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "docs" / "evidence" / "Evidence_Matrix_CANON_v2.csv"
NOVI = ROOT / "docs" / "case001" / "novi_E_ID_redovi.csv"

# E-363: PPIZ članak 151. (FAKT, verificiran)
E363 = [
    "E-363", "2026-12-19", "", "Prostorni plan / Pravna osnova",
    "Istarska županija (PPIŽ)", "SN IŽ 14/2016, str. 124, čl. 151.",
    "FAKT (izvornik verificiran 22.12.2026.): čl. 151. st. 2. PPIŽ-a – energetska i materijalna oporaba otpada može se provoditi u industrijskim postrojenjima koja ispunjavaju zakonske uvjete; st. 3. – lokacije građevina za obradu/oporabu otpada određuju se u prostornim planovima uređenja gradova i općina. POSLJEDICA: PPIŽ delegira određivanje lokacije na PPUO; središnje pitanje E-353 (po kojoj odredbi PPUO-a je Koromačno/I1 dobilo lokaciju za oporabu) dobiva županijsku podlogu.",
    "docs/Prostorni-planovi/PPIZ_2016_procisceni.pdf",
    "FAKT (službeni glasilo, verificiran)",
    "E2A80F935815624F9A1F5543EF29C3A60C9FAEC848776D6D6FEBFF951F41658F",
    "E-342; E-350; E-353; E-360; E-361"
]

# E-364..E-367: Žalbe Povjereniku (FAKT, dokaz slanja)
ZALBE = [
    ["E-364", "2026-12-22", "", "Žalba Povjereniku / QAL2-AST", "MZOZT", "HZ-2026-018",
     "Žalba zbog šutnje uprave na zahtjev od 15.11.2026. za QAL2 i AST izvješća AMS ispusta rotacijske peći Holcim Koromačno 2023.-2025. MZOZT potvrdio zaprimanje 2.12.2026., najavio produljenje 15 dana. Rok istekao 15.12.2026. bez odgovora. Poslano Povjerenici 22.12.2026.",
     "docs/Zalbe-Povjereniku/01_Podnesak_HZ-2026-018_REDAKTIRANO.pdf",
     "FAKT (dokaz slanja)", "[HASH]", "E-038; E-163; E-335"],
    
    ["E-365", "2026-12-22", "", "Žalba Povjereniku / Dioksini-furani", "MZOZT", "HZ-2026-021",
     "Žalba zbog šutnje na zahtjev od 20.11.2026. za cjelovita laboratorijska izvješća mjerenja dioksina i furana (PCDD/PCDF) na ispustu Z1 Holcim Koromačno 2025.-2026. Rok 15 dana istekao 7.12.2026. bez odgovora. Poslano Povjerenici 22.12.2026.",
     "docs/Zalbe-Povjereniku/02_Podnesak_HZ-2026-021_REDAKTIRANO.pdf",
     "FAKT (dokaz slanja)", "[HASH]", "E-038; E-163; E-335"],
    
    ["E-366", "2026-12-22", "", "Žalba Povjereniku / KOdeCO strateški status", "MINGO", "HZ-2026-022",
     "Žalba zbog šutnje na zahtjev od 28.11.2026. za odluku o uvrštenju KOdeCO na Listu strateških projekata, sporazum o pripremi 27.11.2025., tromjesečna izvješća Operativne skupine. Rok istekao 14./15.12.2026. bez odgovora. Poslano Povjerenici 22.12.2026.",
     "docs/Zalbe-Povjereniku/03_Podnesak_HZ-2026-022_REDAKTIRANO.pdf",
     "FAKT (dokaz slanja)", "[HASH]", "E-015; E-044; E-163"],
    
    ["E-367", "2026-12-22", "", "Žalba Povjereniku / KOdeCO + V. izmjene PPUO", "Općina Raša", "HZ-2026-023",
     "Žalba zbog šutnje na zahtjev od 28.11.2026. za dopis MINGO o KOdeCO predstavljen vijećnicima 26.11.2026., posljednju verziju tekstualnih odredbi V. izmjena PPUO, izvješće o javnoj raspravi 10.8.-8.9.2026. Rok istekao 14./15.12.2026. bez odgovora. Poslano Povjerenici 22.12.2026.",
     "docs/Zalbe-Povjereniku/04_Podnesak_HZ-2026-023_REDAKTIRANO.pdf",
     "FAKT (dokaz slanja)", "[HASH]", "E-342; E-343; E-350; E-163"]
]

# E-368: Analiza PPUO Raše (TVRDNJA, stručno očitovanje)
E368 = [
    "E-368", "2026-12-22", "", "Analiza / Stručno očitovanje", "Neovisna analiza (Ondina/Luana)",
    "—",
    "Analiza službenih dokumenata PPUO Raša: zona Koromačno = I1 (proizvodna), ne IS (infrastrukturna). ZPUIŽ upozorenje 2.3.2026. (URBROJ 2163-20/1-26-5) na neusklađenost s PPIŽ. Odluka načelnika 3.4.2026. o neprovođenju SPUO unatoč upozorenju Natura Histrica. TVRDNJA: dozvole od 2015. nisu usklađene s PPUO (I1 ≠ IS/K3). OTVORENO: Čl. 151. PPIŽ (E-363) delegira lokacije na PPUO — tražiti izričitu odredbu.",
    "docs/Analize/2026-12-22_ANALIZA_PPUO_RASA_KOROMACNO.md",
    "TVRDNJA (stručno očitovanje)", "[HASH]",
    "E-342; E-343; E-350; E-353; E-363"
]

def main():
    # 1. Učitaj CANON
    with CANON.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    hdr = rows[0]
    data = rows[1:]
    
    # 2. Obriši prazne retke (0 ili <11 stupaca)
    clean = [r for r in data if len(r) >= 11]
    removed = len(data) - len(clean)
    print(f"[i] CANON: {len(data)} redaka -> {len(clean)} (obrisano {removed} praznih)")
    
    # 3. Učitaj novi_E_ID_redovi.csv
    if NOVI.exists():
        with NOVI.open(encoding="utf-8-sig", newline="") as f:
            new_rows = [r for r in csv.reader(f) if r and r[0].startswith("E-")]
    else:
        new_rows = []
        print(f"[!] {NOVI} ne postoji")
    
    ids = {r[0] for r in clean if r and r[0].startswith("E-")}
    added = 0
    
    # 4. Dodaj E-355..E-362
    for r in new_rows:
        if r[0] in ids:
            print(f"[skip] {r[0]} već u CANON-u")
            continue
        if len(r) != 11:
            print(f"[!] {r[0]} ima {len(r)} stupaca -> preskočeno")
            continue
        clean.append(r)
        ids.add(r[0])
        added += 1
        print(f"[+] {r[0]} <- {r[7][:60]}...")
    
    # 5. Dodaj E-363..E-368
    extras = [E363] + ZALBE + [E368]
    for r in extras:
        if r[0] in ids:
            print(f"[skip] {r[0]} već u CANON-u")
            continue
        clean.append(r)
        ids.add(r[0])
        added += 1
        print(f"[+] {r[0]} <- {r[7][:60]}...")
    
    # 6. Validacija
    bad = [(i, len(x)) for i, x in enumerate(clean) if len(x) != 11]
    if bad:
        print(f"\n[STOP] {len(bad)} redaka s krivim brojem stupaca:")
        for i, n in bad[:5]:
            print(f"  redak {i}: {n} stupaca -> {clean[i][0] if clean[i] else '(prazno)'}")
        return
    
    # 7. Zapiši
    with CANON.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(hdr)
        w.writerows(clean)
    
    print(f"\n[OK] zapisano. dodano {added} redaka. ukupno {len(clean)} (bez zaglavlja).")
    print(f"[OK] zadnji ID = {sorted(ids, key=lambda x: int(x[2:]))[-1]}")

if __name__ == "__main__":
    main()