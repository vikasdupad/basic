for i in range(1,11):
	print(i)
 
i = 0
while i > 0:
	print(i)
	i+=1
marks = int(input("Enter marks (0-100): "))

if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 35:
    grade = "C"
else:
    grade = "Fail"

print("Grade:", grade)

age = int(input("Enter age: "))
has_id = input("Do you have an ID? (yes/no): ").strip().lower() == "yes"

if age >= 18 and has_id:
    print("Entry allowed.")
elif age < 18 or not has_id:
    print("Entry denied.")

balance = 1000
withdraw = int(input("Enter amount to withdraw: "))

if withdraw > 0:
    if withdraw <= balance:
        balance -= withdraw
        print("Withdrawn:", withdraw, "| Remaining balance:", balance)
    else:
        print("Insufficient balance.")
else:
    print("Amount must be greater than zero.")

n = int(input("Enter a number: "))
label = "Even" if n % 2 == 0 else "Odd"
print(label)

command = input("Enter command (start, stop, status): ").strip().lower()

match command:
    case "start":
        print("Service started.")
    case "stop":
        print("Service stopped.")
    case "status":
        print("Service is running normally.")
    case _:
        print(f"Unknown command: '{command}'")

raw_scores = {"alice": 84, "bob": 91, "carol": 73, "dave": 65}

passed_upper = {name.upper(): score for name, score in raw_scores.items() if score >= 75}
print("Passed (>=75):", passed_upper)

def even_numbers(limit):
    for n in range(0, limit + 1, 2):
        yield n

evens = list(even_numbers(12))
print("Even numbers up to 12:", evens)

from collections import defaultdict

items = [
    ("apple", "fruit"),
    ("carrot", "vegetable"),
    ("banana", "fruit"),
    ("spinach", "vegetable"),
]

grouped = defaultdict(list)
for name, category in items:
    grouped[category].append(name)

for category, names in grouped.items():
    print(f"{category}: {', '.join(names)}")

results = [
    ("Test 1", 76),
    ("Test 2", 91),
    ("Test 3", 68),
]

top_test, top_score = max(results, key=lambda entry: entry[1])
low_test, low_score = min(results, key=lambda entry: entry[1])

print(f"Highest: {top_test} ({top_score})")
print(f"Lowest:  {low_test} ({low_score})")

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

num = 5
print(f"{num}! = {factorial(num)}")

rows = [
    ("CPU", 12.5, 4500),
    ("RAM", 8.0, 2800),
    ("SSD", 25.0, 6200),
]

print(f"{'Part':<8} {'Share':>7} {'Price':>8}")
print("-" * 25)
for part, share, price in rows:
    print(f"{part:<8} {share:>6.1f}% {price:>8}")