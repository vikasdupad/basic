# In working directory stage
prices = [120, 45, 80, 30]
total = 0

for price in prices:
    total += price

print("Total cost:", total

# In staged area;
count = int(input("Start countdown from: "))

while count > 0:
    print(count)
    count -= 1

print("Blast off!")

#After commiting code;
def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

bill = get_float("Enter total bill amount: ")
tip_percent = get_float("Enter tip percentage (e.g., 15): ")

tip = bill * (tip_percent / 100)
total = bill + tip
print(f"Tip: {tip:.2f} | Total: {total:.2f}"))
