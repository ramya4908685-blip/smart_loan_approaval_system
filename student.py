# Student Report Card Generator

num_students = int(input("Enter number of students (max 5): "))

for i in range(num_students):
    print("\nStudent", i + 1)

    name = input("Enter student name: ")

    mark1 = float(input("Enter marks for Subject 1: "))
    mark2 = float(input("Enter marks for Subject 2: "))
    mark3 = float(input("Enter marks for Subject 3: "))

    total = mark1 + mark2 + mark3
    average = total / 3

    # Pass/Fail Status
    if mark1 >= 35 and mark2 >= 35 and mark3 >= 35:
        status = "Pass"
    else:
        status = "Fail"

    # Grade Assignment
    if average >= 90:
        grade = "A+"
    elif average >= 75:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 50:
        grade = "C"
    elif average >= 35:
        grade = "D"
    else:
        grade = "F"

    print("\n----- Report Card -----")
    print("Name   :", name)
    print("Total  :", total)
    print("Average:", round(average, 2))
    print("Status :", status)
    print("Grade  :", grade)
    print("-----------------------")
