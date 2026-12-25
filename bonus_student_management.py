from assignment5_functions import calculate_grade

students = {}

def read_marks():
    marks = []
    for subject in range(1, 4):
        while True:
            try:
                score = float(input(f"Subject {subject}: "))
                if 0 <= score <= 100:
                    marks.append(score)
                    break
            except ValueError:
                print("Please enter a number.")
            print("Marks must be between 0 and 100.")
    return marks

def average(roll):
    return sum(students[roll]["marks"]) / 3

def show(roll):
    student = students[roll]
    score = average(roll)
    print(roll, student["name"], student["marks"])
    print(f"Average: {score:.2f}, Grade: {calculate_grade(score)}")

def add_student():
    roll = input("Roll number: ").strip()
    if not roll:
        print("Roll number required")
        return
    if roll in students:
        print("Roll number already exists")
        return
    name = input("Name: ").strip()
    while not name:
        name = input("Name cannot be empty. Enter name: ").strip()
    students[roll] = {"name": name.title(), "marks": read_marks()}
    print("Student added")

def view_all():
    if not students:
        print("No students")
    for roll in students:
        show(roll)

def search_student():
    roll = input("Roll number: ").strip()
    if roll in students:
        show(roll)
    else:
        print("Roll number not found")

def update_marks():
    roll = input("Roll number: ").strip()
    if roll in students:
        students[roll]["marks"] = read_marks()
        print("Marks updated")
    else:
        print("Roll number not found")

def delete_student():
    roll = input("Roll number: ").strip()
    if roll in students:
        del students[roll]
        print("Student deleted")
    else:
        print("Roll number not found")

def show_topper():
    if not students:
        print("No students")
        return
    highest = -1
    for roll in students:
        if average(roll) > highest:
            highest = average(roll)
            best = roll
    print("Class topper")
    show(best)

def exit_program():
    print("Goodbye!")

while True:
    print("1 Add, 2 View all, 3 Search, 4 Update marks, 5 Delete, 6 Topper, 7 Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_all()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_marks()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        show_topper()
    elif choice == "7":
        exit_program()
        break
    else:
        print("Invalid choice")
