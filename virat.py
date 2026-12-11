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

numbers = [1, 2, 3, 4, 5, 6]
even_squares = [n * n for n in numbers if n % 2 == 0]

print("Even squares:", even_squares)

while True:
    try:
        marks = int(input("Enter marks (0-100): "))
        if 0 <= marks <= 100:
            print("Recorded marks:", marks)
            break
        print("Enter a number between 0 and 100.")
    except ValueError:
        print("Invalid input. Please enter an integer.")

        raw_ids = [101, 102, 101, 105, 102, 108]
unique_ids = sorted(set(raw_ids))

print("Unique IDs:", unique_ids)
print("Total unique:", len(unique_ids))

text = input("Enter a word: ").strip().lower()
reversed_text = text[::-1]

if text == reversed_text:
    print(f"'{text}' is a palindrome.")
else:
    print(f"'{text}' is not a palindrome.")