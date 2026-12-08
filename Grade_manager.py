def calculate_grade():

    mark1 = float(input("Enter Tamil mark: "))  
    mark2 = float(input("Enter English mark: "))
    mark3 = float(input("Enter Maths mark: "))
    mark4 = float(input("Enter Science mark: "))
    mark5 = float(input("Enter Social Science mark: "))
    marks = [mark1, mark2, mark3, mark4, mark5]
    average = sum(marks) / len(marks)
    print("Average mark: ", average)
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
