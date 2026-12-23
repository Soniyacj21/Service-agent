import io
from pathlib import Path

import pymupdf
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

pdf_path = Path("data/Residence_law_arab.pdf")
out_path = Path("data/processed/Residence_law_arab.txt")
out_path.parent.mkdir(parents=True, exist_ok=True)

doc = pymupdf.open(pdf_path)
pages = []
for i, page in enumerate(doc):
    pix = page.get_pixmap(dpi=300)                       # PDF page -> picture
    img = Image.open(io.BytesIO(pix.tobytes("png")))     # picture -> image object
    text = pytesseract.image_to_string(img, lang="ara")  # image -> Arabic text
    pages.append(f"[PAGE {i + 1}]\n{text}")
    print(f"page {i + 1} done")

out_path.write_text("\n\n".join(pages), encoding="utf-8")
print("saved to", out_path)