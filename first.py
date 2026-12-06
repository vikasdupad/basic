def add(a,b):
    return a +b
ob = add(10,20)

def sub (a, b):
    return a - b
print(sub(10, 20))

def mul(a, b):
    return a * b
print(mul(10, 20))

print("Use the multiplication table; ")
for i in range(1,6):
    for j in range(1,11):
        print(f"{i} X {j} = {i*j}")
    print(" ")