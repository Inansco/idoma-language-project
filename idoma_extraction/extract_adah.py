
from datasets import load_dataset
import json
import os

dataset = load_dataset(
    "mrheartng/adah-idoma"
)

os.makedirs("adah_extracted", exist_ok=True)

for split, records in dataset.items():
    output = []

    for row in records:
        output.append({
            "file_name": row["file_name"],
            "idoma": row["transcription"],
            "english": row["english"]
        })

    path = f"adah_extracted/{split}.json"

    with open(path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"{split}: {len(output)} records")

print("Extraction completed!")
