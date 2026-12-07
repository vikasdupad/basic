# In working directory;
number = int(input("Enter a number: "))

if number % 2 == 0:
    print(number, "is even.")
else:
    print(number, "is odd.")


#  In staged area;

count = int(input("Start countdown from: "))

while count > 0:
    print(count)
    count -= 1

print("Blast off!")
