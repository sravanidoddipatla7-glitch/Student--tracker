print("-------------------------------------------")
print("        STUDENT PROGRESS TRACKER SYSTEM")
print("-------------------------------------------")

# PART 1: WELCOME SCREEN
name = input("Enter Student Name: ")
student_class = input("Enter Class: ")
roll = input("Enter Roll Number: ")

while True:       # menu loop
    # PART 2: ENTER SUBJECT MARKS
    sub_count = int(input("\nHow many subjects do you want to enter? "))

    marks = []
    for i in range(1, sub_count + 1):
        m = float(input(f"Enter marks for subject {i}: "))
        marks.append(m)

    total = sum(marks)
    average = total / sub_count

    # PART 3: GRADE CALCULATION
    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 50:
        grade = "C"
    elif average >= 35:
        grade = "D"
    else:
        grade = "Fail"

    # PART 4: PASS / FAIL LOGIC
    if any(m < 35 for m in marks):
        result = "FAIL"
    else:
        result = "PASS"

    # PART 5: PRINT REPORT
    print("\n-------------------------------------------")
    print("              STUDENT PROGRESS REPORT")
    print("-------------------------------------------")

    print(f"Name       : {name}")
    print(f"Class      : {student_class}")
    print(f"Roll No    : {roll}")
    print(f"Total Marks: {total}")
    print(f"Average    : {average:.2f}")
    print(f"Grade      : {grade}")
    print(f"Result     : {result}")
    print("-------------------------------------------\n")

    # PART 6: MENU SYSTEM
    print("What do you want to do next?")
    print("1. Enter marks again")
    print("2. View report again")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "2":
        # print report again (simple repeat)
        print("\n-------------------------------------------")
        print("              STUDENT PROGRESS REPORT")
        print("-------------------------------------------")

        print(f"Name       : {name}")
        print(f"Class      : {student_class}")
        print(f"Roll No    : {roll}")
        print(f"Total Marks: {total}")
        print(f"Average    : {average:.2f}")
        print(f"Grade      : {grade}")
        print(f"Result     : {result}")
        print("-------------------------------------------\n")

    elif choice == "3":
        print("\nExiting the system... Thank you!")
        break
