name = input()
m1 = int(input())
m2 = int(input())
m3 = int(input())

total = m1 + m2 + m3
percentage = (total / 300) * 100

if percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 40:
    grade = "C"
else:
    grade = "F"

print(name)
print("Total:", total, "/300")
print("Percentage:", percentage, "%")
print("Grade:", grade)
