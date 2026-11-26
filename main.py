print("STUDENT GRADE CALCULATOR")

name = input("Enter student name: ")

m1 = int(input("Enter subject 1 marks: "))
m2 = int(input("Enter subject 2 marks: "))
m3 = int(input("Enter subject 3 marks: "))

total = m1 + m2 + m3
average = total / 3

if m1 < 0 or m2 < 0 or m3 < 0 or max(m1, m2, m3) > 100:
    print("Invalid marks")
else:
    if min(m1, m2, m3) < 35:
        grade = "F"
        result = "FAIL"
    else:
        result = "PASS"
        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        else:
            grade = "D"

    print("\nStudent:", name)
    print("Total:", total, "/ 300")
    print("Average:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)