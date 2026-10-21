import json
from pathlib import Path
from collections import Counter

folder = Path("data/dictionary")

source = folder / "idoma_dictionary_combined.json"
records = json.loads(source.read_text(encoding="utf-8"))

sentence_starts = (
    "he ", "she ", "they ", "we ", "i ",
    "you ", "where ", "when ", "why ",
    "what ", "who ", "how "
)

for record in records:
    english = record["english"].strip()
    count = len(english.split())
    lower = english.lower()

    if lower.startswith(sentence_starts) or english.endswith(("?", "!", ".")):
        record["record_type"] = "sentence"
    elif count > 1:
        record["record_type"] = "phrase"
    else:
        record["record_type"] = "word"

output = folder / "idoma_dictionary_classified.json"

output.write_text(
    json.dumps(records, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("===== CLASSIFICATION REPORT =====")
for category, count in Counter(
    record["record_type"] for record in records
).items():
    print(f"{category}: {count}")

print("Saved:", output)