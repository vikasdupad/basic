
#
def name():
    print("Vikas Dupad")
    print("This is my first python program")

name()

print("Hello, world!")
print("vikas dupad")

print("Vikas Dupad")
print("Mallikarjuna Dupada")

print("Vikasa\n Dupada")

print("Vikasa\nDupada")

print("Vikas",end=" ")
print("Dupad")

def sum_even_numbers(nums: list[int]) -> int:
    total = 0
    for n in nums:
        if n % 2 == 0:
            total += n
    return total


print(sum_even_numbers([1, 4, 7, 10, 12]))  # 26
print(sum_even_numbers([]))              # 0
