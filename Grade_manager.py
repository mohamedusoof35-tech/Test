
def student_result():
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

            if mark >= 90:
                grade = "A"
            elif mark >= 70:
                grade = "C"
            else:
                grade = "E"

            print(f"{name:<11}{mark:<8}{grade}")

            total += mark

            if mark > highest:
                highest = mark

            if mark < lowest:
                lowest = mark

        average = total / len(students)

        print("\nAverage:", round(average, 1), end=" ")
        print("Highest:", highest, end=" ")
        print("Lowest:", lowest)

    except (ValueError, ZeroDivisionError) as e:
        print("Error:", e)


student_result()
