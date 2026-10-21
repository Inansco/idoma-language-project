import json
from pathlib import Path

stories = [
    {
        "id": "ST001",
        "title": "A Visit to the Farm",
        "category": "farming",
        "dialect": "Otukpo Idoma",
        "source": "original_project_prompt",
        "permission_status": "original_english_prompt",
        "sentences": [
            {
                "id": "ST001-S001",
                "english": "Early in the morning, my father asked me to follow him to the farm because we had a lot of work to do.",
                "idoma": "",
                "reviewer_1": {
                    "status": "pending",
                    "notes": ""
                },
                "reviewer_2": {
                    "name": "",
                    "status": "pending",
                    "notes": ""
                },
                "final_status": "pending"
            },
            {
                "id": "ST001-S002",
                "english": "When we arrived at the farm, we discovered that some animals had entered the field and destroyed many of our crops.",
                "idoma": "",
                "reviewer_1": {
                    "status": "pending",
                    "notes": ""
                },
                "reviewer_2": {
                    "name": "",
                    "status": "pending",
                    "notes": ""
                },
                "final_status": "pending"
            },
            {
                "id": "ST001-S003",
                "english": "My father told me that we must repair the fence before returning home, otherwise the animals might come back during the night.",
                "idoma": "",
                "reviewer_1": {
                    "status": "pending",
                    "notes": ""
                },
                "reviewer_2": {
                    "name": "",
                    "status": "pending",
                    "notes": ""
                },
                "final_status": "pending"
            }
        ]
    }
]

path = Path("data/original_stories/stories.json")

path.write_text(
    json.dumps(stories, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("Stories created:", len(stories))
print("Sentences created:", sum(
    len(story["sentences"]) for story in stories
))
print("Saved to:", path)
