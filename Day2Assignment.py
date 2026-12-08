def calculate_grade():

    mark1 = float(input("Enter first mark: "))  
    mark2 = float(input("Enter second mark: "))
    mark3 = float(input("Enter third mark: "))
    marks = [mark1, mark2, mark3]
    average = sum(marks) / len(marks)
    if average >= 90:
        print("Grade: A")
    elif average >= 80:
        print("Grade: B")   
    elif average >= 70:
        print("Grade: C")   
    elif average >= 60:
        print("Grade: D")
    else:   
        print("Grade: F")

calculate_grade()
