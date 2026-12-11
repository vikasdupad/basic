prices = [120, 45, 80, 30]
total = 0

for price in prices:
    total += price

print("Total cost:", total)

sentence = input("Enter a sentence: ").strip()
words = sentence.lower().split()

counts = {}
for word in words:
    cleaned = word.strip(".,!?;:\"'")
    if cleaned:
        counts[cleaned] = counts.get(cleaned, 0) + 1

for word, count in counts.items():
    print(f"{word}: {count}")

def calculate_total(bill, tip_percent=15):
    tip = bill * (tip_percent / 100)
    return bill + tip

print("Default tip total:", round(calculate_total(500), 2))
print("Custom tip total:", round(calculate_total(500, 10), 2))