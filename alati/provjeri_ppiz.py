# -*- coding: utf-8 -*-
# pokreni:  python alati/provjeri_ppiz.py
import re, sys
from pathlib import Path
try:
    from pypdf import PdfReader
except ImportError:
    sys.exit("pip install pypdf")
pdf = Path("docs/Prostorni-planovi/PPIZ_2016_procisceni.pdf")
if not pdf.exists():
    sys.exit("Nema PDF-a - prvo ga preuzmi (Korak 1).")
r = PdfReader(str(pdf))
print(f"[i] ukupno stranica: {len(r.pages)}")
for i, p in enumerate(r.pages):
    t = p.extract_text() or ""
    if re.search(r"\b151\b", t) and re.search(r"(oporaba|otpad|cement|gorivo)", t, re.I):
        print(f"\n===== PDF stranica {i+1} =====")
        print(t[:1800])