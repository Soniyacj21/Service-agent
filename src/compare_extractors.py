import unicodedata
from pathlib import Path

import pymupdf
from pypdf import PdfReader

pdf = Path("data/Residence_law_arab.pdf")
PAGE = 2  # page 3 (counting starts at 0)

pypdf_text = PdfReader(pdf).pages[PAGE].extract_text()
pymupdf_text = pymupdf.open(pdf)[PAGE].get_text()

print("--- pypdf (raw) ---")
print(pypdf_text[:300])

print("\n--- pypdf + NFKC ---")
print(unicodedata.normalize("NFKC", pypdf_text)[:300])

print("\n--- PyMuPDF (raw) ---")
print(pymupdf_text[:300])

print("\n--- PyMuPDF + NFKC ---")
print(unicodedata.normalize("NFKC", pymupdf_text)[:300])