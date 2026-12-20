# -*- coding: utf-8 -*-
r"""eojn_registar_semafor.py
Pravi semafor na EOJN Registru ugovora (547 redaka).
Ulaz: ContractRegistryExport*.xlsx (kolone: Naziv/OIB ugovaratelja, Iznos bez PDV-a,
Iznos izmjene..., Ukupni iznos..., Isplaćeni iznos, CPV, Datum sklapanja, Status ugovora).
Izlaz: docs/case001/registar_semafor.json + docs/case001/ugovori_registar.csv
"""
import sys, json, math, csv, re
from pathlib import Path
from collections import Counter
import openpyxl

BENFORD = [math.log10(1 + 1 / d) for d in range(1, 10)]

def ld(v):
    try:
        s = f"{abs(float(v)):.10g}".lstrip("0").lstrip(".")
    except Exception:
        return None
    return int(s[0]) if s and s[0].isdigit() and s[0] != "0" else None

def benford(vals):
    ds = [d for v in vals if (d := ld(v)) is not None]
    n = len(ds)
    if n < 30:
        return None, n
    c = [ds.count(d) for d in range(1, 10)]
    chi2 = sum(((x - n * p) ** 2) / (n * p) for x, p in zip(c, BENFORD))
    return round(chi2, 3), n

def shannon(vals):
    ds = [d for v in vals if (d := ld(v)) is not None]
    n = len(ds)
    if not n:
        return None
    cnt = Counter(ds)
    p = [c / n for c in cnt.values()]
    return round(-sum(x * math.log2(x) for x in p), 3)

def num(v):
    try:
        return float(str(v).replace("e", "").replace(" ", "").replace(",", "."))
    except Exception:
        return 0.0

def main(path):
    ws = openpyxl.load_workbook(path, read_only=True).active
    rows_iter = ws.iter_rows(values_only=True)
    hdr = [str(c) if c is not None else "" for c in next(rows_iter)]
    idx = {name: i for i, name in enumerate(hdr) if name}

    recs = []
    for r in rows_iter:
        if r is None or all(c is None for c in r):
            continue
        d = {k: r[i] for k, i in idx.items() if i < len(r)}
        recs.append(d)

    vendors, vendor_sum = Counter(), Counter()
    ukupni, isplate, pocetni, izmjene = [], [], [], []
    annex_flags, big_annex = [], []
    cpv_vendor_window = Counter()

    for d in recs:
        v = str(d.get("Naziv ugovaratelja") or "").strip()
        oib = str(d.get("OIB ugovaratelja") or "").strip()
        poc = num(d.get("Iznos bez PDV-a"))
        izm = num(d.get("Iznos izmjene bez PDV-a"))
        ukk = num(d.get("Ukupni iznos (sa izmjenama) bez PDV-a")) or (poc + izm)
        isp = num(d.get("Isplaćeni iznos"))
        if ukk > 0: ukupni.append(ukk)
        if poc > 0: pocetni.append(poc)
        if izm > 0: izmjene.append(izm)
        if isp > 0: isplate.append(isp)
        if v:
            vendors[v] += 1
            vendor_sum[v] += ukk
        ratio = (izm / poc) if poc > 0 else 0.0
        if ratio > 0.10:
            annex_flags.append({"evid": d.get("Evid. Broj"), "vendor": v,
                                "pocetni": poc, "izmjena": izm, "ratio": round(ratio, 3)})
        if ukk > 500000:
            big_annex.append({"evid": d.get("Evid. Broj"), "vendor": v, "ukupno": ukk,
                              "predmet": str(d.get("Predmet nabave") or "")[:90]})
        cpv = str(d.get("CPV") or "")[:8].strip()
        datum = str(d.get("Datum sklapanja") or "")[:7]
        if oib and cpv:
            cpv_vendor_window[(oib, cpv, datum)] += 1

    split = [{"oib": k[0], "cpv": k[1], "mjesec": k[2], "n": c}
             for k, c in cpv_vendor_window.items() if c >= 3]

    chi_uk, n_uk = benford(ukupni)
    chi_isp, n_isp = benford(isplate)
    top_v = vendor_sum.most_common(10)
    sum_all = sum(vendor_sum.values()) or 1

    rep = {
        "n_ugovora": len(recs),
        "benford_ukupno": {"chi2": chi_uk, "n": n_uk,
                           "tumacenje": "chi2>20.09 (df=8, p<0.01) = statisticka INDIKACIJA, NE dokaz prevare"},
        "benford_isplate": {"chi2": chi_isp, "n": n_isp},
        "shannon_ukupno": shannon(ukupni),
        "vendor_top10": [{"vendor": v, "n_ug": vendors[v], "eur": round(s, 2),
                          "udio_vrijednosti": round(s / sum_all, 4)} for v, s in top_v],
        "aneks_gt10pct": annex_flags[:25],
        "aneks_gt10pct_broj": len(annex_flags),
        "veliki_ugovori_gt500k": big_annex[:15],
        "moguce_cijepanje_isti_oib_cpv_mjesec_ge3": split[:15],
    }

    outdir = Path("docs/case001")
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "registar_semafor.json").write_text(
        json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")

    with (outdir / "ugovori_registar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["contract_id", "authority", "vendor", "initial_value", "annex_value", "cpv_or_date"])
        for d in recs:
            w.writerow([d.get("Evid. Broj"), d.get("Naručitelj"),
                        str(d.get("Naziv ugovaratelja") or ""),
                        num(d.get("Iznos bez PDV-a")),
                        num(d.get("Iznos izmjene bez PDV-a")),
                        str(d.get("CPV") or "")[:8]])

    print(json.dumps(rep, ensure_ascii=False, indent=2)[:4000])
    print(f"\n[OK] {outdir/'registar_semafor.json'}")
    print(f"[OK] {outdir/'ugovori_registar.csv'} ({len(recs)} redaka)")

if __name__ == "__main__":
    main(sys.argv[1])