n = int(input("Enter number of subjects: "))
total = 0
credits = 0

for i in range(n):
    c = int(input("Enter subject credit: "))
    g = float(input("Enter grade point: "))
    total += c * g
    credits += c

cgpa = total / credits
print("CGPA:", round(cgpa, 2))