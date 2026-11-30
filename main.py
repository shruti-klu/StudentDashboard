from functools import total_ordering
print("================================")
print("     STUDENT DASHBOARD")
print("================================")
NumberofStudents = int(input("Enter number of students: "))
for i in range(NumberofStudents):
    print("\n===== STUDENT", i+1, "DETAILS =====")
    # Reading Student Information
    Studentid = int(input("Enter Student ID: "))
    Studentname = input("Enter your name: ")
    Subject1 = input("Enter your subject1: ")
    Subject2 = input("Enter your subject2: ")
    Subject3 = input("Enter your subject3: ")
    NumofHrspersubject1 = int(input("Enter hours for subject1: "))
    NumofHrspersubject2 = int(input("Enter hours for subject2: "))
    NumofHrspersubject3 = int(input("Enter hours for subject3: "))
    Date = input("Enter your date: ")
    total_hours = (NumofHrspersubject1 +
                   NumofHrspersubject2 +
                   NumofHrspersubject3)

    average_hours = total_hours / 3
 #print("\n===== STUDENT REPORT =====")

    print("Student ID:", Studentid)
    print("Student Name:", Studentname)
    print("Subject 1:", Subject1)
    print("Subject 2:", Subject2)
    print("Subject 3:", Subject3)

    print("Hours for Subject 1:", NumofHrspersubject1)
    print("Hours for Subject 2:", NumofHrspersubject2)
    print("Hours for Subject 3:", NumofHrspersubject3)

    print("Date:", Date)
    print("Total hours:", total_hours)
    print("Average hours:", average_hours)

    # Applying Conditional Statements

    if total_hours >= 9:
        print("You are maintaining a good study schedule!")
    else:
        print("You have to increase the number of study hours!")