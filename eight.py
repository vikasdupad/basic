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