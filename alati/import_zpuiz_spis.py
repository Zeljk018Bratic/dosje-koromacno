# -*- coding: utf-8 -*-
r"""import_zpuiz_spis.py
Uvoz ZPUIZ spisa V. ID PPUO Raša + revizija podzemlja u CANON v2.
Radi: kopiranje s kanonskim nazivima -> SHA-256 -> duplikat-provjera
      -> detekcija zadnjeg E-ID -> generiranje docs/case001/novi_E_ID_redovi.csv
      -> ispis UPDATE-a za E-343 (sada imamo izvornik, ne samo screenshot)
"""
import csv, hashlib, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DL   = Path(r"C:\Users\zeljk\Downloads")
SPIS = ROOT / "docs" / "Prostorni-planovi" / "ZPUIZ-spis-V_ID_PPUO_Rasa"
ANA  = ROOT / "docs" / "Analize"
CASE = ROOT / "docs" / "case001"
CANON= ROOT / "docs" / "evidence" / "Evidence_Matrix_CANON_v2.csv"
SPIS.mkdir(parents=True, exist_ok=True); CASE.mkdir(parents=True, exist_ok=True)

# (izvor u Downloads, kanonski naziv, URBROJ, datum, kratki opis za CSV)
DOCS = [
 ("PPO Rasa.pdf",
  "00_2023-2026_Opcina_Rasa_kompilacija_akti.pdf",
  "2163-31-2/1-23-5; 2163-31-1-26-4; 2163-08-02/6-25-2", "2023-2026",
  "Kompilacija akata Općine Raša: zahtjev za mišljenje o SPUO (25.5.2023.), Odluka o izradi V. ID (23.1.2026., KLASA 024-02/26-01/14), mišljenje IŽ-UOR Bruno Kostelić (4.11.2025., 'ne može se isključiti značajan utjecaj'), Odluka o 1. izmjeni Odluke o izradi (SN 05/26)."),
 ("Izmjena i dopuna  V PPORasa.pdf",
  "01_2023-06-30_ZPUIZ_pocetni_stav.pdf",
  "KLASA 350-01/23-01/5; URBROJ 2163-20-01/2-23-02", "2023-06-30",
  "Početni stručni stav ZPUIŽ-a kao polazište za izradu plana; sadrži čl. 103. PPIŽ (zabrana širenja GP u smjeru eksploatacijskog polja <500 m, čl. 47. ZPU uvjet izgrađenosti >80%)."),
 ("PPO Rasa v.pdf",
  "02_2026-03-02_ZPUIZ_ocitovanje_URBROJ-5.pdf",
  "KLASA 350-02/23-04/09; URBROJ 2163-20/1-26-5", "2026-03-02",
  "Očitovanje ZPUIŽ-a: neusklađenost s PPIŽ - širenje TC Koromačno prema jugu na eksploatacijsko polje nije moguće; izdvojeni dio luke nije planiran PPIŽ-om."),
 ("PPO Rasa vx.pdf",
  "03_2026-05-06_ZPUIZ_pozornica_Odluka_URBROJ-6.pdf",
  "KLASA 350-02/23-04/09; URBROJ 2163-20/1-26-6", "2026-05-06",
  "Požurnica ZPUIŽ-a: traži se Odluka o 1. izmjeni Odluke o izradi (SN 05/26) s dopisom po čl. 90. ZPU, mišljenje IŽ-UOR i Odluka o ocjeni potrebe SPUO."),
 ("PPO Rasa vxz.pdf",
  "04_2026-05-14_ZPUIZ_zahtjevi_URBROJ-8.pdf",
  "KLASA 350-02/23-04/09; URBROJ 2163-20/1-26-8", "2026-05-14",
  "4 zahtjeva ZPUIŽ-a: sukladnost Zakonu/Pravilniku 106/98; usklađenost s PPIŽ; dostava obavijesti o raspravi 15 dana prije (čl. 19. Uredbe 115/15) + Prijedlog Plana na CD-u s dwg (čl. 101. ZPU); Konačni prijedlog u elaboratu radi mišljenja (čl. 107. ZPU)."),
 ("PPO Rasa vxzt.pdf",
  "04b_2026-05-14_ZPUIZ_zahtjevi_URBROJ-8_DUPLIKAT.pdf",
  "KLASA 350-02/23-04/09; URBROJ 2163-20/1-26-8", "2026-05-14",
  "DUPLIKAT datoteke 04 (isti URBROJ/datum/tekst) - provjera hashom, ne unositi u matricu ako je identičan."),
 ("PPO Rasa vxztk.pdf",
  "05_2026-09-02_ZPUIZ_pozornica_CD.pdf",
  "e-mail Vedrana Perić 02.09.2026. 09:38", "2026-09-02",
  "Požurnica e-mailom: Općina je bila dužna dostaviti Prijedlog Plana na CD-u prema točki 3. zahtjeva od 14.5.2026.; traži se žurna dostava."),
 ("PPO Rasa vxztkf.pdf",
  "06_2026-09-03_ZPUIZ_sluzbena_biljeska_URBROJ-11.pdf",
  "KLASA 350-02/23-04/09; URBROJ 2163-20/1-26-11", "2026-09-03",
  "Službena bilješka ravnateljice: 3.9.2026. zaprimljen Prijedlog V. ID PPUO Raša na CD-u. FAKT: dostava dan nakon požurnice - dokazuje postupanje Općine."),
 ("PPO Rasa vxztkfr.pdf",
  "07_2026-09-07_ZPUIZ_misljenje_Prijedlog_URBROJ-12.pdf",
  "KLASA 350-02/23-04/09; URBROJ 2163-20/1-26-12", "2026-09-07",
  "Konačno mišljenje o Prijedlogu Plana: utvrđena neusklađenost ISKLJUČIVO za Brovinje (pogrešno primijenjen čl. 87. umjesto 88. PPIŽ za naselje <100 st.; krivi broj povremenih stanovnika). NAPOMENA: mišljenje ne spominje ranija upozorenja (-5,-6,-8) o Koromačnu/čl. 103. PPIŽ - praznina dokumentirana, bez pripisivanja namjere."),
 ("Analiza_V_ID_PPUO_Rasa_za_strucnu_provjeru.pdf",
  "2026-12-18_ANALIZA_V_ID_PPUO_RASA_ZA_STRUCNU_PROVJERU.pdf",
  "vlastiti radni dokument", "2026-12-18",
  "Radna analiza za stručnu provjeru: hronologija D4-D12/J1-J10, provjera roka obavijesti (e-pošta 3.8. = 7 dana prije rasprave vs. rok 15 dana), mišljenje -12 samo Brovinje, Uredba 3/17 čl. 29-31 + Direktiva 2001/42/EZ Prilog II."),
 ("Detaljna_revizija_Prostorna_slika_i_podzemlje_Labinstine_2026-12-18.pdf",
  "2026-12-18_DETALJNA_REVIZIJA_PROSTORNA_SLIKA_I_PODZEMLJE.pdf",
  "13 ZPPI zahtjeva + 1 stručna inicijativa", "2026-12-18",
  "Paket ZPPI (18.12.2026.) - vodni resursi i podzemlje: HGI 48/20 (nedostatna pouzdanost povijesnih trasiranja), trasiranja Fonte Gaja/Kokoti (15/95 dana), Bubić jama 21 dan, JKGN-02 Središnja Istra 1717 km2 (77% ranjivost, 771 mil m3/god), tvornica izvan zona sanitarne zaštite ali unutar područja za zahvaćanje vode (odluke IŽ 12/05, 2/11; III. zona Blaž ~7,3 km), 432 uzorka 2020-2025, inicijativa za neovisnu hidrogeološku studiju. ISPRAVAK: Direktiva 2020/2184 - 0,10 ug/l za ZBROJ 20 PFAS-a i 0,50 ug/l ukupni PFAS (ne zasebno po PFAS-u)."),
]

def h(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest().upper()

def last_eid():
    with CANON.open(encoding="utf-8-sig", newline="") as f:
        ids = [int(r["ID"].lstrip("E-")) for r in csv.DictReader(f) if r.get("ID","").startswith("E-")]
    return max(ids) if ids else 0

def main():
    nid = last_eid()
    print(f"[i] Zadnji E-ID u CANON v2: E-{nid}\n")
    hashes, rows = {}, []
    for src_name, canon_name, urb, datum, opis in DOCS:
        src = DL / src_name
        if not src.exists():
            print(f"[MISS] {src_name}"); continue
        dst = (ANA / canon_name) if canon_name.startswith("2026-") else SPIS / canon_name
        shutil.copy2(src, dst)
        hashes[canon_name] = h(dst)
        print(f"[OK] {canon_name}  {hashes[canon_name][:16]}...")

    # duplikat provjera
    a = hashes.get("04_2026-05-14_ZPUIZ_zahtjevi_URBROJ-8.pdf")
    b = hashes.get("04b_2026-05-14_ZPUIZ_zahtjevi_URBROJ-8_DUPLIKAT.pdf")
    if a and b:
        if a == b:
            dup = SPIS / "04b_2026-05-14_ZPUIZ_zahtjevi_URBROJ-8_DUPLIKAT.pdf"
            print(f"\n[DUPLIKAT] 04 i 04b IDENTIČNI -> brišem 04b")
            dup.unlink(); hashes.pop("04b_2026-05-14_ZPUIZ_zahtjevi_URBROJ-8_DUPLIKAT.pdf", None)
        else:
            print("\n[RAZLIKA] 04 i 04b imaju različit hash (e-mail headeri) -> zadrži oba, unesi samo 04")

    # UPDATE E-343 (sada imamo izvornik)
    src5 = hashes.get("02_2026-03-02_ZPUIZ_ocitovanje_URBROJ-5.pdf")
    if src5:
        print(f"\n[UPDATE E-343] Lokacija -> docs/Prostorni-planovi/ZPUIZ-spis-V_ID_PPUO_Rasa/02_2026-03-02_ZPUIZ_ocitovanje_URBROJ-5.pdf")
        print(f"[UPDATE E-343] Dokazna_vrijednost -> {src5}")

    # generiraj retke (preskače 04b duplikat i 02 koji je već E-343)
    skip = {"02_2026-03-02_ZPUIZ_ocitovanje_URBROJ-5.pdf",
            "04b_2026-05-14_ZPUIZ_zahtjevi_URBROJ-8_DUPLIKAT.pdf"}
    veze = {"00": "E-343; E-350", "01": "E-343", "03": "E-343; E-350",
            "04": "E-343; E-350; E-354", "05": "E-352; E-353",
            "06": "E-342; E-344; E-354", "07": "E-343; E-344; E-352",
            "2026-12-18_ANALIZA": "E-343; E-350; E-357",
            "2026-12-18_DETALJNA": "E-339; E-216; E-217; E-078; E-342"}
    with (CASE / "novi_E_ID_redovi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        for src_name, canon_name, urb, datum, opis in DOCS:
            if canon_name in skip or canon_name not in hashes: continue
            nid += 1
            loc = f"docs/Analize/{canon_name}" if canon_name.startswith("2026-") else f"docs/Prostorni-planovi/ZPUIZ-spis-V_ID_PPUO_Rasa/{canon_name}"
            key = canon_name[:2] if canon_name[:2].isdigit() else canon_name[:14]
            w.writerow([f"E-{nid}", datum, "", "ZPUIŽ spis / Prostorno uređenje" if key.isdigit() else "Analiza / Revizija",
                        "Zavod za prostorno uređenje Istarske županije" if key.isdigit() else "vlastiti rad / institucije",
                        urb, opis, loc, "DOKUMENTIRANO", hashes[canon_name],
                        veze.get(key, "E-343; E-350")])
            print(f"[ROW] E-{nid} <- {canon_name}")
    print(f"\n[OK] docs/case001/novi_E_ID_redovi.csv ({nid} je zadnji novi ID)")
    print("[!] Zalijepi retke u Evidence_Matrix_CANON_v2.csv IZMEĐU E-342 i E-344")
    print("[!] Ručno ažuriraj E-343 (Lokacija + hash gore)")
    print("[!] OTVORENO: urbroji -7 i -9 nisu u arhivi -> ZPPI prema ZPUIŽ-u")

if __name__ == "__main__":
    main()