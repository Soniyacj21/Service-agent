import re
import unicodedata
from pathlib import Path

from pypdf import PdfReader

DATA = Path("data")
OUT = DATA / "processed"
OUT.mkdir(exist_ok=True)


def clean(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)      # fix special Arabic letter forms
    text = re.sub(r"[\u064B-\u0652\u0640]", "", text)  # remove diacritics and tatweel
    text = re.sub(r"[ \t]+", " ", text)             # many spaces -> one space
    text = re.sub(r"\n{3,}", "\n\n", text)          # many blank lines -> one
    return text.strip()


def report(name: str, text: str) -> None:
    bad = text.count("\ufffd")
    print(f"{name}: {len(text)} characters, {bad} broken characters")


# 1) PDFs with a good text layer: extract page by page
for pdf_name in ["Labour_law_eng.pdf", "Residence_law_eng.pdf", "Labour_law_arab.pdf"]:
    reader = PdfReader(DATA / pdf_name)
    pages = [f"[PAGE {i + 1}]\n{clean(p.extract_text() or '')}" for i, p in enumerate(reader.pages)]
    text = "\n\n".join(pages)
    (OUT / f"{Path(pdf_name).stem}_clean.txt").write_text(text, encoding="utf-8")
    report(pdf_name, text)

# 2) The OCR file we made earlier: just clean it
ocr_text = (OUT / "Residence_law_arab.txt").read_text(encoding="utf-8")
ocr_clean = clean(ocr_text)
(OUT / "Residence_law_arab_clean.txt").write_text(ocr_clean, encoding="utf-8")
report("Residence_law_arab (OCR)", ocr_clean)