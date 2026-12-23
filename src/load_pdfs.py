from pathlib import Path
from pypdf import PdfReader

DATA_DIR = Path("data")

for pdf_path in DATA_DIR.glob("*.pdf"):
    reader = PdfReader(pdf_path)
    print(f"\n=== {pdf_path.name} | pages: {len(reader.pages)} ===")
    first_page_text = reader.pages[0].extract_text()
    print(first_page_text[:500])