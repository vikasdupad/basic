
#Enabling the even numbers
for i in range(0,101,2):
  print(i)  		 	 		 

#Enabling odd numbers;
for i in range(1,100,2):
	print(i)

#Enabling tables:
for i in range(5):
	for j in range(11):
	  print(f"{i} X  {j} = {i*j} ")            

from __future__ import annotations

import json
from pathlib import Path
import statistics


def summarize_scores(file_path: str | Path) -> dict[str, float | int]:
    path = Path(file_path)
    data = json.loads(path.read_text(encoding="utf-8"))

    scores = [
        float(item["score"])
        for item in data
        if isinstance(item, dict) and isinstance(item.get("score"), (int, float))
    ]

    if not scores:
        raise ValueError("No valid numeric 'score' values found.")

    return {
        "count": len(scores),
        "min": min(scores),
        "max": max(scores),
        "mean": round(statistics.mean(scores), 2),
        "median": round(statistics.median(scores), 2),
    }


if __name__ == "__main__":
    sample_file = Path("scores.json")
    sample_file.write_text(
        json.dumps(
            [
                {"name": "Asha", "score": 88},
                {"name": "Rohan", "score": 92.5},
                {"name": "Meera", "score": 79},
                {"name": "Kabir", "score": None},
            ],
            indent=2,
        ),
        encoding="utf-8",
    )

    summary = summarize_scores(sample_file)
    print(summary)

