def analyze_result(name, roll, marks):
    total = sum(marks)
    average = total / len(marks)

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    print("\nStudent:", name, "(Roll:", roll, ")")
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)

    print("Subjects below 40:", end=" ")
    found = False

    for i in range(len(marks)):
        if marks[i] < 40:
            print("Subject", i + 1, end=" ")
            found = True

    if not found:
        print("None")

name = input("Enter student name: ")
roll = int(input("Enter roll number: "))

marks = []

for i in range(5):
    mark = float(input("Enter marks for Subject " + str(i + 1) + ": "))
    marks.append(mark)

analyze_result(name, roll, marks)