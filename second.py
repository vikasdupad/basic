
#simple practice problems for different programming languages

for i in range(0,101,2):
    print(i,end=" ")
i = 0
while i < 101:
    if i % 2 ==0:
        print(i)
    else:
        print("not even number; ") 
    i+=1

#simple practice problems for different programming languagesfrom __future__ import annotations

from collections.abc import Iterator
from pathlib import Path


def iter_error_lines(log_path: str | Path, keyword: str = "ERROR") -> Iterator[str]:
    path = Path(log_path)
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            if keyword in line:
                yield line.rstrip("\r\n")


if __name__ == "__main__":
    sample_log = Path("app.log")
    sample_log.write_text("INFO start\nERROR disk full\nINFO ok\n", encoding="utf-8")
    for err_line in iter_error_lines(sample_log):
        print(err_line)



notes_file = "notes.txt"

with open(notes_file, "w", encoding="utf-8") as f:
    f.write("First line\n")
    f.write("Second line\n")

with open(notes_file, "r", encoding="utf-8") as f:
    content = f.read()

print("File contents:\n" + content)

subjects = ["DSA", "DDCO", "Probability"]
marks = [88, 92, 81]

for idx, (subject, score) in enumerate(zip(subjects, marks), start=1):
    print(f"{idx}. {subject}: {score}/100")

    text = input("Enter a word: ").strip().lower()
reversed_text = text[::-1]

if text == reversed_text:
    print(f"'{text}' is a palindrome.")
else:
    print(f"'{text}' is not a palindrome.")

point = (12, 20)
x, y = point

print(f"x = {x}, y = {y}")

scores = [72, 85, 90, 64]

all_passed = all(s >= 35 for s in scores)
any_distinction = any(s >= 85 for s in scores)

print("All passed:", all_passed)
print("Any distinction:", any_distinction)

students = [
    {"name": "Aarav", "marks": 82},
    {"name": "Diya", "marks": 95},
    {"name": "Rohan", "marks": 78},
]

by_marks_desc = sorted(students, key=lambda s: s["marks"], reverse=True)

for s in by_marks_desc:
    print(f"{s['name']}: {s['marks']}")

    class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def summary(self):
        return f"{self.owner} - Balance: {self.balance}"

acct = BankAccount("Vikas", 500)
acct.deposit(250)
print(acct.summary())

tasks = ["Pull latest code", "Write unit tests", "Review diff", "Push branch"]

for idx, task in enumerate(tasks, start=1):
    print(f"Step {idx}: {task}")

from collections import Counter

grades = ["A", "B", "A", "C", "B", "A", "D"]
grade_counts = Counter(grades)

print("Grade counts:", dict(grade_counts))
print("Most common:", grade_counts.most_common(2))

import json

profile = {
    "language": "Python",
    "level": "beginner",
    "topics_completed": ["loops", "dicts", "classes"],
}

json_text = json.dumps(profile, indent=2)
print("Serialized JSON:\n" + json_text)

loaded = json.loads(json_text)
print("Completed count:", len(loaded["topics_completed"]))