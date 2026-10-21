import json
import re
from pathlib import Path

source = Path("sources/research_papers/idoma_ogbobitaa_raw.txt")
text = source.read_text(encoding="utf-8")

start = text.find("Further Examples of Idoma Descriptive Riddles")
end = text.find("Class control", start)

if start == -1 or end == -1:
    raise SystemExit("Could not locate the complete riddles section.")

section = text[start:end]

pattern = re.compile(
    r"(?m)^\s*(\d{1,2})\.\s*Id\b"
)

matches = list(pattern.finditer(section))
records = []

for index, match in enumerate(matches):
    number = int(match.group(1))

    block_end = (
        matches[index + 1].start()
        if index + 1 < len(matches)
        else len(section)
    )

    block = section[match.end():block_end]

    # Split Idoma and English sections.
    parts = re.split(r"\bEng\.\s*", block, maxsplit=1)

    if len(parts) != 2:
        continue

    idoma_part, english_part = parts

    # Extract the teacher's riddle, excluding pupil answers.
    idoma_part = re.split(
        r"(?m)^\s*B\s*[–-]",
        idoma_part,
        maxsplit=1
    )[0]

    english_part = re.split(
        r"(?m)^\s*B\s*[–-]",
        english_part,
        maxsplit=1
    )[0]

    idoma = re.sub(r"\s+", " ", idoma_part).strip()
    english = re.sub(r"\s+", " ", english_part).strip()

    idoma = re.sub(r"^A\s*[.–-]\s*", "", idoma)
    english = re.sub(r"^A\s*[.–-]\s*", "", english)

    if not idoma or not english:
        continue

    records.append({
        "riddle_number": number,
        "english": english,
        "idoma": idoma,
        "english_word_count": len(english.split()),
        "category": "riddle",
        "source": "The Pedagogical Perspectives of Idoma Ogbobitaa",
        "verified": False,
        "review_status": "pending",
        "permission_status": "not_confirmed"
    })

output = Path("data/sentences/idoma_riddles_candidates.json")
output.parent.mkdir(parents=True, exist_ok=True)

output.write_text(
    json.dumps(records, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("Extracted records:", len(records))
print("Long records (10+ words):",
      sum(r["english_word_count"] >= 10 for r in records))

for record in records:
    print(
        f"Riddle {record['riddle_number']}: "
        f"{record['english_word_count']} words"
    )

print("Saved to:", output)
