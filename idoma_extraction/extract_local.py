import csv
import json
import re
from pathlib import Path
from bs4 import BeautifulSoup

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "data" / "dictionary"
OUTPUT.mkdir(parents=True, exist_ok=True)

words = []
sentences = []

sources = {
    "idu_word-list_1960_01.html": ("UCLA 1960", "vocabulary"),
    "idu_word-list_1962_02.html": ("UCLA 1962", "vocabulary"),
    "idu_word-list_1962_03.html": ("UCLA 1962", "sentence"),
}

# Extract UCLA records
for filename, (source, record_type) in sources.items():
    path = BASE / "ucla_pages" / filename

    soup = BeautifulSoup(
        path.read_text(encoding="utf-8"),
        "html.parser"
    )

    count = 0

    for row in soup.find_all("tr"):
        cells = row.find_all(["td", "th"], recursive=False)
        values = [cell.get_text(" ", strip=True) for cell in cells]

        if len(values) < 3 or not values[0].isdigit():
            continue

        record = {
            "english": values[2],
            "idoma": values[1],
            "source": source,
            "record_type": record_type,
            "dialect": "unverified",
            "verified": False,
        }

        if record_type == "sentence":
            sentences.append(record)
        else:
            words.append(record)

        count += 1

    print(f"{filename}: {count} records")

# Extract ASJP records
asjp = json.loads(
    (BASE / "idoma_asjp.json").read_text(encoding="utf-8")
)

asjp_count = 0

for line in asjp.get("txt", "").splitlines():
    match = re.match(
        r"^\s*\d+\s+([^\t]+)\t(.+?)\s*//\s*$",
        line
    )

    if not match:
        continue

    english, idoma = match.groups()

    words.append({
        "english": english.strip(),
        "idoma": idoma.strip(),
        "source": "ASJP",
        "record_type": "vocabulary",
        "dialect": "unverified",
        "verified": False,
    })

    asjp_count += 1

print(f"ASJP: {asjp_count} records")

# Remove exact duplicate translation pairs
def deduplicate(records):
    unique = []
    seen = set()

    for record in records:
        key = (
            record["english"].casefold(),
            record["idoma"].casefold()
        )

        if key not in seen:
            seen.add(key)
            unique.append(record)

    return unique

words = deduplicate(words)
sentences = deduplicate(sentences)

# Save JSON and CSV
def save(name, records):
    json_path = OUTPUT / f"{name}.json"
    csv_path = OUTPUT / f"{name}.csv"

    json_path.write_text(
        json.dumps(records, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    fields = [
        "english",
        "idoma",
        "source",
        "record_type",
        "dialect",
        "verified"
    ]

    with csv_path.open(
        "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

save("idoma_dictionary_combined", words)
save("idoma_sentences", sentences)

print("\n===== EXTRACTION COMPLETE =====")
print("Unique vocabulary/phrase pairs:", len(words))
print("Unique sentences:", len(sentences))
print("Saved to:", OUTPUT)
