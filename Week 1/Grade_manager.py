
students = []


# Function to calculate grade
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Function to add student
def add_student():
    try:
        name = input("Enter student name: ").strip()

        if not name:
            print("Error: Name cannot be empty!")
            return

        mark = float(input("Enter student mark: "))

        if mark < 0 or mark > 100:
            print("Error: Mark must be between 0 and 100!")
            return

        grade = get_grade(mark)

        student = {
            "name": name,
            "mark": mark,
            "grade": grade
        }

        students.append(student)

        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Please enter a valid number.")


# Function to show results
def show_results():

    if len(students) == 0:
        print("No students available!")
        return

    print("\n-----------------------------------")
    print(f"{'Name':<15} {'Mark':<10} {'Grade':<10}")
    print("-----------------------------------")

    marks = []

    for student in students:
        print(
            f"{student['name']:<15} "
            f"{student['mark']:<10.1f} "
            f"{student['grade']:<10}"
        )

        marks.append(student["mark"])

    print("-----------------------------------")

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Average : {average:.1f}")
    print(f"Highest : {highest:.1f}")
    print(f"Lowest  : {lowest:.1f}")


# Main menu
while True:

    print("\n===== STUDENT GRADE MANAGER =====")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            show_results()

        elif choice == 3:
            print("Thank you! Program closed.")
            break

        else:
            print("Invalid choice! Select 1, 2 or 3.")

    except ValueError:
        print("Invalid input! Please enter a number.")
