# Student Study Pattern Tracker

print("================================")
print("       STUDENT DASHBOARD")
print("================================")

# LAMBDA FUNCTIONS
calculate_average = lambda total, subjects: total / subjects
study_status = lambda total: "Good Study Schedule" if total >= 9 else "Increase Study Hours"

# Empty list to store all student records
student = []


def get_student_details():
    """Accept student details and return them as a dictionary."""
    studentid = int(input("Enter Student ID: "))
    studentname = input("Enter Student Name: ")
    sub1 = input("Enter Subject 1: ")
    sub2 = input("Enter Subject 2: ")
    hrs_for_sub1 = int(input("Enter Hours for Subject 1: "))
    hrs_for_sub2 = int(input("Enter Hours for Subject 2: "))

    return {
        "studentid": studentid,
        "studentname": studentname,
        "sub1": sub1,
        "sub2": sub2,
        "HrsforSub1": hrs_for_sub1,
        "HrsforSub2": hrs_for_sub2,
    }


def calculate_hours(student_record):
    """Add total, average, and study status to a student record."""
    total = student_record["HrsforSub1"] + student_record["HrsforSub2"]
    average = calculate_average(total, 2)
    status = study_status(total)
    student_record["total"] = total
    student_record["average"] = average
    student_record["status"] = status


def display_students():
    """Display every student record currently stored in this run."""
    if len(student) == 0:
        print("\nNo student records available.")
        return

    print("\n========== STUDENT RECORDS ==========")
    for record in student:
        print("\nStudent ID:", record["studentid"])
        print("Student Name:", record["studentname"])
        print("Subject 1:", record["sub1"])
        print("Subject 2:", record["sub2"])
        print("Hours for Subject 1:", record["HrsforSub1"])
        print("Hours for Subject 2:", record["HrsforSub2"])
        print("Total Hours:", record["total"])
        print("Average Hours:", record["average"])
        print("Study Status:", record["status"])
        print("--------------------------------")


def search_student():
    """Find and display a student by ID."""
    search_id = int(input("Enter Student ID to Search: "))
    for record in student:
        if record["studentid"] == search_id:
            print("\nStudent Found!")
            print("Student Name:", record["studentname"])
            print("Total Hours:", record["total"])
            print("Average Hours:", record["average"])
            print("Study Status:", record["status"])
            return
    print("Student Record Not Found.")


def main():
    """Run the Student Dashboard menu."""
    while True:
        print("\n========== STUDENT DASHBOARD MENU ==========")
        print("1. Add Student Record")
        print("2. Display All Student Records")
        print("3. Search Student Record")
        print("4. Exit")
        choice = input("Enter Your Choice: ")

        if choice == "1":
            print("\nEnter Student Details")
            student_record = get_student_details()
            calculate_hours(student_record)
            student.append(student_record)
            print("\nStudent Record Added Successfully!")
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("\nThank You for Using Student Dashboard!")
            break
        else:
            print("\nInvalid Choice! Please Select 1 to 4.")


if __name__ == "__main__":
    main()
