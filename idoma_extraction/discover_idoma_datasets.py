from huggingface_hub import HfApi

api = HfApi()

queries = ["idoma", "idu", "nigerian languages"]

found = {}

for query in queries:
    print(f"\nSearching: {query}")

    try:
        datasets = api.list_datasets(search=query, limit=100)

        for dataset in datasets:
            repo_id = dataset.id

            if repo_id not in found:
                found[repo_id] = {
                    "id": repo_id,
                    "private": dataset.private,
                    "gated": dataset.gated,
                }

    except Exception as error:
        print("Search error:", error)

print("\n===== DATASET DISCOVERY =====")

for item in found.values():
    print(
        item["id"],
        "| private:", item["private"],
        "| gated:", item["gated"]
    )

print("\nTotal discovered:", len(found))
