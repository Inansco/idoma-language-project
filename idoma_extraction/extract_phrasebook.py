import json
import requests
from pathlib import Path
from bs4 import BeautifulSoup

url = "https://en.wikivoyage.org/wiki/Idoma_phrasebook"

response = requests.get(
    url,
    headers={"User-Agent": "IdomaCorpusResearch/0.1 (educational research)"},
    timeout=30
)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
lists = soup.select("dl")

if not lists:
    raise RuntimeError("No definition lists found.")

first = lists[0]

# Wikivoyage definition lists generally pair dt (English)
# with dd (Idoma). Inspect unexpected structures rather than
# silently pairing incorrect values.
records = []
pending_english = None

for element in first.find_all(["dt", "dd"], recursive=False):
    value = element.get_text(" ", strip=True)

    if element.name == "dt":
        pending_english = value

    elif element.name == "dd" and pending_english and value:
        records.append({
            "english": pending_english,
            "idoma": value,
            "source": url,
            "record_type": "unreviewed",
            "dialect": "unverified",
            "verified": False
        })
        pending_english = None

output = Path("data/phrases/wikivoyage_candidates.json")
output.parent.mkdir(parents=True, exist_ok=True)

output.write_text(
    json.dumps(records, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("Candidate pairs:", len(records))
print("Saved:", output)

for record in records[:15]:
    print(record["english"], "=>", record["idoma"])