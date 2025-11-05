def calculate_student_performance():
    subject1_marks=float(input("enter marks for subject1(out of 100)"))
    subject2_marks=float(input("enter marks for subject2(out of 100)"))
    subject3_marks=float(input("enter marks for subject3(out of 100)"))


    if not(0<=subject1_marks<=100 and 0<=subject2_marks<=100 and 0<=subject3_marks<=100):
        print("error:marks must be between 0 and 100")
        return

    
    total_marks=subject1_marks + subject2_marks + subject3_marks
    percentage=(total_marks/300)*100


    if percentage >=80:
        grade = "A"
    elif 70 <=percentage <80:
        grade = "B"
    elif 60 <=percentage <70:
        grade = "C"
    elif 40 <=percentage <60:
        grade = "D"
    else:
        grade = "F"

    print("\nTotal marks:",total_marks)
    print("Percentage:",percentage)
    print("Grade:",grade)
calculate_student_performance()
        
        
