
import csv
import json
from pathlib import Path
from huggingface_hub import hf_hub_download

REPO = "lbourdois/panlex"
OUTPUT = Path("panlex_idoma")
OUTPUT.mkdir(exist_ok=True)

print("Downloading PanLex CSV...")
print("This may be a large download.")

csv_path = hf_hub_download(
    repo_id=REPO,
    filename="panlex.csv",
    repo_type="dataset"
)

print("Downloaded:", csv_path)
print("Extracting Idoma records...")

records = []
seen = set()
scanned = 0

with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")

    print("Columns:", reader.fieldnames)

    if "639-3" not in reader.fieldnames or "vocab" not in reader.fieldnames:
        raise ValueError("Unexpected CSV columns. Check the delimiter.")

    for row in reader:
        scanned += 1

        if (row.get("639-3") or "").strip().lower() == "idu":
            word = (row.get("vocab") or "").strip()
            variety = (row.get("var_code") or "").strip()

            if word:
                key = (word.casefold(), variety)

                if key not in seen:
                    seen.add(key)

                    records.append({
                        "idoma": word,
                        "language_code": "idu",
                        "language_name": row.get("639-3_english_name"),
                        "var_code": variety,
                        "variety_name": row.get("english_name_var"),
                        "source": REPO,
                        "verified": False
                    })

        if scanned % 1000000 == 0:
            print(
                f"Scanned {scanned:,} rows | "
                f"Idoma entries: {len(records):,}",
                flush=True
            )

json_path = OUTPUT / "idoma_panlex.json"
csv_output = OUTPUT / "idoma_panlex.csv"

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(records, file, ensure_ascii=False, indent=2)

with open(csv_output, "w", encoding="utf-8", newline="") as file:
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
    writer.writerows(records)

print("\nEXTRACTION COMPLETE")
print("Total rows scanned:", f"{scanned:,}")
print("Unique Idoma entries:", f"{len(records):,}")
print("JSON:", json_path)
print("CSV:", csv_output)
