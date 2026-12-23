import json
import os
import time
from pathlib import Path

import numpy as np
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

chunks = json.loads(Path("data/processed/chunks.json").read_text(encoding="utf-8"))
texts = [c["text"] for c in chunks]

BATCH = 50
vectors = []
for start in range(0, len(texts), BATCH):
    batch = texts[start:start + BATCH]
    for attempt in range(3):  # retry if we hit the free-tier speed limit
        try:
            result = client.models.embed_content(model="gemini-embedding-001", contents=batch)
            break
        except Exception as error:
            print("waiting, then retrying:", str(error)[:80])
            time.sleep(30)
    else:
        raise SystemExit("failed after 3 tries")
    vectors.extend(e.values for e in result.embeddings)
    print(f"embedded {len(vectors)} / {len(texts)}")
    time.sleep(10)  # stay under the free-tier limit

np.save("data/processed/vectors.npy", np.array(vectors))
print("vectors shape:", np.array(vectors).shape)