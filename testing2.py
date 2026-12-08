
def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 70:
        return "C"
    else:
        return "E"


def main():
    try:
        students = {
            "Priya": 92,
            "Arun": 78,
            "Divya": 59
        }

        total = 0
        highest = 0
        lowest = 100

        print("Name       Mark    Grade")

        for name, mark in students.items():

            if mark < 0 or mark > 100:
                raise ValueError("Invalid mark")

            grade = calculate_grade(mark)

            print(f"{name:<11}{mark:<8}{grade}")

            total += mark

            if mark > highest:
                highest = mark

            if mark < lowest:
                lowest = mark

        average = total / len(students)

        print("\nAverage:", round(average, 1))
        print("Highest:", highest)
        print("Lowest:", lowest)

    except ValueError as e:
        print("Error:", e)

    except ZeroDivisionError:
        print("No student records found")


main()
    