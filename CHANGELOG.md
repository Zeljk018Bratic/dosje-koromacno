# CHANGELOG — Dosje Koromačno

## 02.12.2026 — Master index i provjera dokazne matrice

### Dodano
- `nastavili.md` — strukturirani Master Index pravnog statusa, dozvola i otpada, Gospić/Pazin dokaznog niza, mjerenja zraka, arhive i rokova.
- `alati/audit_sync_2026_12_02.py` — skripta za provjeru PDF SHA-256 vrijednosti u CANON v2 i ažuriranje Excel ZPPI evidencije nakon zatvaranja radne knjige.

### Promijenjeno
- Ažuriran status E-144 / HZ-2026-014 nakon isteka roka 01.12.2026. u 23:59; nacrt žalbe Povjereniku označen kao pripremljen, ne kao podnesen.
- U Excel evidenciji označeno je 5 zahtjeva s isteklim rokovima; HZ-2026-014 dobio je traženi status. Formula rokova ponovno je izračunata. Hashovi nisu kopirani jer CSV nema SHA-256 za izričito povezane HZ predmete.
- Završno provjereno 39 PDF referenci koje vode do lokalnih datoteka; popunjeni nedostajući hashovi E-009–E-011; provjereni E-173–E-180; putanje E-090, E-097, E-136, E-138, E-140, E-153-E-156 povezane su s datotekama istog SHA-256.
- Potpuni redak-po-redak izvještaj provjere spremljen je u `docs/evidence/hash_audit_2026-12-02.txt`.
- Završni audit prijavio je 0 nepodudarnih hashova i 30 nedostajućih PDF veza; izvještaj sadrži popis preostalih nedostupnih putanja.

## 11.11.2026 — Matrix v2.1 (Automated update)

### Dodano
- **E-132** — Gospić–Italija–Tipos–Resurs–Kostelac (prekogranični trag; lokalni PDF; riješen sukob s E-121)
- **E-133** — FAZA_2 Detaljna analiza (18.10.2026)
- **E-134** — FAZA_2 Analiza Blasković / blokade (18.10.2026)
- **E-135** — DIRH odbijanje uvida u lab nalaze (Jadranka Krstelj, čl. 57. st. 7.)
- **E-136** — MZOZT Obavijest o produljenju roka (Josip Kovilić, 03.11.2026)
- **E-137** — MZOZT produženje roka ZPPI Sekundar (Ivana Bralić, 20.10.2026)
- **E-138** — MPGI obavijest o postupanju po ZPPI (10.11.2026)

### Manifest
- Tekuća radna verzija matrice: `docs/evidence/Evidence_Matrix_CANON_v2.csv`
- Povijesni snapshot zadržan: `e829439b20907e558510e7357b6b5bbc24600f5d` (`Evidence_Matrix_CANON_v2.csv.OLD`, 31.10.2026)

### README
- Dodana višejezična napomena (HR/EN/DE/IT) o proširenju na 138 dokaza

### Napomena
- E-130 već je sadržavao Kovilić obavijest; E-136 dodan radi eksplicitnog mapiranja iz zahtjeva monitoringa.
- PDF privici za E-135/E-137/E-138 trebaju biti preneseni u `docs/evidence/` ako još nisu.
