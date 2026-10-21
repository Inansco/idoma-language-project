import json
from pathlib import Path

base = Path("data")

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

phrases = load(base / "phrases/phrases.json")
sentences = load(base / "sentences/sentences.json")
candidates = load(base / "phrases/wikivoyage_candidates.json")

def key(record):
    return (
        " ".join(record["english"].casefold().split()),
        " ".join(record["idoma"].casefold().split())
    )

seen = {key(r) for r in phrases + sentences}

new_phrases = []
new_sentences = []

for record in candidates:
    if key(record) in seen:
        continue

    seen.add(key(record))

    english = record["english"].strip()

    # Preliminary classification, subject to manual review
    if english.endswith(("?", ".", "!")) or english.lower().startswith(
        ("how ", "have ", "i ", "you ", "he ", "she ", "they ")
    ):
        record["record_type"] = "sentence"
        new_sentences.append(record)
    else:
        record["record_type"] = "phrase"
        new_phrases.append(record)

def save(path, records):
    path.write_text(
        json.dumps(records, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

save(base / "phrases/phrases_expanded.json", phrases + new_phrases)
save(base / "sentences/sentences_expanded.json", sentences + new_sentences)

print("===== MERGE REPORT =====")
print("New phrases:", len(new_phrases))
print("New sentences:", len(new_sentences))
print("Duplicates skipped:", len(candidates) - len(new_phrases) - len(new_sentences))
print("Total phrases:", len(phrases) + len(new_phrases))
print("Total sentences:", len(sentences) + len(new_sentences))
