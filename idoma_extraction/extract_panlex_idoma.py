
from datasets import load_dataset
import csv
import json
import os

OUTPUT_DIR = "panlex_idoma"
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("Connecting to PanLex...")

dataset = load_dataset(
    "lbourdois/panlex",
    split="train",
    streaming=True
)

results = []
seen = set()
scanned = 0

try:
    for row in dataset:
        scanned += 1

        language_code = str(row.get("639-3") or "").strip().lower()

        if language_code == "idu":
            word = str(row.get("vocab") or "").strip()
            variety = str(row.get("var_code") or "").strip()

            if word:
                key = (word.casefold(), variety)

                if key not in seen:
                    seen.add(key)

                    results.append({
                        "idoma": word,
                        "language_code": language_code,
                        "language_name": row.get("639-3_english_name"),
                        "var_code": variety,
                        "variety_name": row.get("english_name_var"),
                        "source": "PanLex",
                        "verified": False
                    })

        if scanned % 100000 == 0:
            print(
                f"Scanned {scanned:,} records | "
                f"Found {len(results):,} unique Idoma entries",
                flush=True
            )

except KeyboardInterrupt:
    print("\nInterrupted. Saving collected data...")

json_path = os.path.join(OUTPUT_DIR, "idoma_panlex.json")
csv_path = os.path.join(OUTPUT_DIR, "idoma_panlex.csv")

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=2)

with open(csv_path, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "idoma",
            "language_code",
            "language_name",
            "var_code",
            "variety_name",
            "source",
            "verified"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

print("\nEXTRACTION COMPLETED")
print("Records scanned:", scanned)
print("Unique Idoma entries:", len(results))
print("Saved JSON:", json_path)
print("Saved CSV:", csv_path)
