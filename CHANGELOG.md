# Changelog — Dosje Koromačno

## [2026-12-18] — NZZJZIŽ vremenska serija (1999.–2025.), ZPPI E-216 i QA/QC zraka (E-215)
- **ZPPI očitovanje NZZJZIŽ (E-216):** Pohranjen izvorni `.eml` spis od 17. 12. 2026. (Ksenija Jurić, dipl. iur. / mr. sc. Danijela Lazarić Zec); zatvoren status „ČEKA ZPPI“ za Kršan i Svetu Nedelju; ustupljene točke 2 i 3 DZS-u i HZJZ-u.
- **Vremenska serija Labinština 1999.–2025. (E-217, E-218, E-221):** Integrirani podaci iz 22 godišnjaka NZZJZIŽ-a (`data/mohorovic_iozs_final.json`, `data/STOPE_LABINSTINA_VS_IZ.json`) u `index_mohorovic.html` (stacionar DZ Labin, respiratorni sustav X, 20-godišnji demografski deficit −2.391).
- **Forenzička QA/QC provjera zraka Koromačno (E-219, E-220):** Analizirano 1.071–1.078 satnih zapisa ISZZ (`id=40`) i mobilne postaje (`data/ISZZ_KOROMACNO_SVI_POLUTANTI_QAQC.json`); dokumentirano 46 negativnih sati za NO₂ (do −0,552 µg/m³), odstupanje mobilne vs. fiksne postaje (+208% u rujnu) te 17-satni sinkronizirani prekid svih 6 kanala 24. 10. 2026.
- **Matrica dokaza i manifest:** Usklađen `docs/evidence/Evidence_Matrix_CANON_v2.csv` na 11 kanonskih stupaca (ukupno 216 zapisa, zaključno s `E-221`) i ažuriran `MANIFEST-SHA256.txt`.

## 12.12.2026 — Portal, prijevodi i prosinački dokazi

### Dodano i ažurirano
- Dodana središnja portalna navigacija na hrvatsku, englesku, njemačku i talijansku početnu stranicu.
- Ažurirani datumi zadnje izmjene na početnim stranicama i u README datotekama.
- README-i usklađeni s novijim zapisima dokazne matrice: zahtjevi E-181 i E-182, odgovor FZOEU E-183 te MUP zapisi E-184 i E-185.
- Ažurirana višejezična dokumentacija nakon izmjena matrice dokaza od 12.12.2026.

### Privatnost i evidencija
- Javne kopije dvaju MUP PDF-ova uklonjene su iz repozitorija; zapisi E-184/E-185 ostaju u matrici s lokalnim putanjama.
- Ispravljen je opis E-178 u matrici dokaza.
- Izmjene pravne napomene i stranice forenzike evidentirane su u prosinačkom ažuriranju.

## 02.12.2026 — Master index i provjera dokazne matrice

- Dodan `nastavili.md` kao strukturirani master index pravnog statusa, dozvola, otpada, mjerenja, arhive i rokova.
- Ažuriran status E-144 / HZ-2026-014 nakon isteka roka 01.12.2026.; žalba Povjereniku označena je kao pripremljena, ne podnesena.
- Provjereno 39 PDF referenci i SHA-256 vrijednosti; audit je zabilježio nula nepodudarnih hashova te 30 nedostajućih PDF veza.
- Izvještaj spremljen u `docs/evidence/hash_audit_2026-12-02.txt`.

## 11.11.2026 — Evidence Matrix v2.1

- Proširena matrica na E-138 i ažurirane višejezične README napomene.
- Povijesni snapshot matrice od 31.10.2026. zadržan je odvojeno od radne verzije.
