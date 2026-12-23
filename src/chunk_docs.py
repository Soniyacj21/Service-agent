import json
import re
from pathlib import Path

PROC = Path("data/processed")
MAX_CHARS = 1500  # split an article if it is longer than this

DOCS = {
    "Labour_law_eng_clean.txt": ("UAE Labour Law (Decree-Law 33/2021)", "en"),
    "Labour_law_arab_clean.txt": ("UAE Labour Law (Decree-Law 33/2021)", "ar"),
    "Residence_law_eng_clean.txt": ("UAE Entry and Residence Law (Decree-Law 29/2021)", "en"),
    "Residence_law_arab_clean.txt": ("UAE Entry and Residence Law (Decree-Law 29/2021)", "ar"),
}

PAGE = re.compile(r"^\[PAGE (\d+)\]$")
HEADER = re.compile(
    r"^(Federal (Decree by )?Law( by Decree)? No\. \(\d+\) of 2021.*\d+"
    r"|مرسوم بقانون اتحادي.*\d+)$"
)
ARTICLE_PATTERNS = [
    re.compile(r"^Article\s*\(?\s*(\d+)\s*\)?\s*$", re.I),
    re.compile(r"^(?:المادة|املادة)\s*\(?\s*(\d+)\s*\)?\s*$"),
    re.compile(r"^\(?\s*(\d+)\s*\)?\s*(?:المادة|املادة)\s*$"),
]


def article_number(line):
    for pattern in ARTICLE_PATTERNS:
        match = pattern.match(line)
        if match:
            return match.group(1)
    return None


def split_long(text):
    parts, current = [], ""
    for line in text.split("\n"):
        if len(current) + len(line) > MAX_CHARS and current:
            parts.append(current.strip())
            current = ""
        current += line + "\n"
    if current.strip():
        parts.append(current.strip())
    return parts


chunks = []
for filename, (law, lang) in DOCS.items():
    lines = (PROC / filename).read_text(encoding="utf-8").split("\n")
    page, article, article_page, buffer = 1, "preamble", 1, []
    found = 0

    def flush():
        text = "\n".join(buffer).strip()
        if text:
            for part in split_long(text):
                chunks.append({"law": law, "lang": lang, "article": article,
                               "page": article_page, "text": part})

    for line in lines:
        line = line.strip()
        if HEADER.match(line):
            continue
        page_match = PAGE.match(line)
        if page_match:
            page = int(page_match.group(1))
            continue
        number = article_number(line)
        if number:
            flush()
            article, article_page, buffer = number, page, []
            found += 1
        else:
            buffer.append(line)
    flush()
    print(f"{filename}: {found} articles found")

Path("data/processed/chunks.json").write_text(
    json.dumps(chunks, ensure_ascii=False, indent=2), encoding="utf-8")
print("total chunks:", len(chunks))
print("longest chunk:", max(len(c["text"]) for c in chunks), "characters")