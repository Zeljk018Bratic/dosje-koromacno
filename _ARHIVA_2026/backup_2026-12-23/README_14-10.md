# PAKET 14-10-2026 — dubinska provjera registara i cjelovite Studije
**Redoslijed:** (1) PRVO izvrši večerašnji push `SVE_U_REPO_13-10.ps1` (validacijska vrata za 44 reda matrice!). (2) TEK NAKON uspješnog pusha dodaj ovaj paket zasebnim commitom — NE miješati u isti commit jer novi redovi E-045…E-059 mijenjaju broj redova matrice.
**Commit naredbe (nakon što se paket kopira u klon C:\Users\zeljk\dosje-lf):**
```
git add docs/Evidence/E-MATRIX_NOVI_REDOVI_E045-E059.csv docs/Forenzika/2026-10-14_DUBINSKA_PROVJERA_REGISTRI_I_STUDIJA.md docs/Pravni-akti/2026-10-14_OLAF_ADDENDUM_Ares9536412_DRAFT.md docs/Akcija/RASA_VIJECE_14-10-2026_DODATAK.md SHA256_DOKAZI_14-10-2026.txt
git commit -m "Dokazi E-045..E-059: registar OD, screening 2021, PUO akti, cjelovita Studija, dubinska provjera 14-10"
git push
git rev-parse HEAD:docs
```
**VAŽNO — veliki binarni dokazi IZVAN repoa:** PUO_2026-08-14_STUDIJA_cjelovita.pdf (100,6 MB) i ostali PDF-ovi spremaju se lokalno u `C:\Dokazi_E-2026-10\`; u repo idu samo hash i URL (vidi SHA256_DOKAZI_14-10-2026.txt i E-matricu).
**OLAF dodatak:** ne šaljeti prije nego Qwen ugrade novi root hash docs/ i prije potvrde da nema novih Ares poruka u threadu.
**Arhiva čekanja (Željko, iz preglednika):** HTML izvornici N1 (15.09.) i istra24 (zbor) + labin.com — izravno skidanje vraća 403; sačuvati kao PDF/HTML i poslati hash.

### Ažuriranje stanja dokaza (18. 12. 2026. · E-216 – E-221)
- **Zdravstveni pokazatelji Labinštine (1999.–2025.):** Objedinjena 22-godišnja serija NZZJZIŽ-a (`data/mohorovic_iozs_final.json`) potvrđuje kontinuirani prirodni pad (−2.391 stanovnika, 2000.–2019.) i 31,0% udjela Labina u stacionarima IDZ-a u 2025. (`E-217`, `E-221`).
- **ZPPI trag (17. 12. 2026.):** NZZJZIŽ službeno potvrdio da ne izrađuje usporedne pokazatelje Labin vs. IŽ/RH (`E-216`); rok od 15 dana teče za DZS i HZJZ.
- **QA/QC kakvoće zraka Koromačno:** Analiza ISZZ (`id=40`) i mobilne postaje bilježi 0 zakonskih prekoračenja u jesen 2026., ali dokumentira 46 negativnih satnih očitanja za NO₂ i 17-satni sinkronizirani prekid svih kanala 24. 10. 2026. (`E-219`, `E-220`).
