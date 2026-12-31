
from dataclasses import dataclass, asdict
from datetime import datetime
import csv
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# File names
JSON_FILE = "students.json"
CSV_FILE = "students.csv"

# Lambda function
calculate_average = lambda total, count: total / count

# Dataclass
@dataclass
class Student:
    student_id: str
    name: str
    subjects: dict
    study_date: str
    total_hours: float
    average_hours: float
    status: str

# Function to accept valid study hours
def get_hours(subject):
    while True:
        try:
            value = input(
                f"Enter study hours for {subject} (Press Enter to skip): "
            ).strip()
            if value == "":
                return None
            hours = float(value)
            if hours < 0:
                print("Hours cannot be negative.")
            else:
                return hours
        except ValueError:
            print("Invalid input! Enter a number.")

# Function to validate date
def get_date():
    while True:
        study_date = input("Enter Date (DD-MM-YYYY) (Press Enter to skip): ").strip()
        if study_date == "":
            return None
        try:
            datetime.strptime(study_date, "%d-%m-%Y")
            return study_date
        except ValueError:
            print("Invalid date format!")

# Function to calculate study status
def get_status(total):
    if total >= 9:
        return "Good Study Schedule"
    elif total >= 5:
        return "Moderate Study Schedule"
    else:
        return "Increase Study Hours"

# Function to save student records in JSON
def save_json(students):

    try:
        student_data = [asdict(student) for student in students]
        with open(JSON_FILE, "w") as file:
            json.dump(student_data, file, indent=4)
        print("Student records saved in JSON successfully!")
    except OSError as error:
        print("Error saving JSON file:", error)

# Function to load student records from JSON
def load_json():
    try:
        with open(JSON_FILE, "r") as file:
            student_data = json.load(file)
        students = []
        for record in student_data:
            student = Student(**record)
            students.append(student)
        print("Student records loaded successfully!")
        return students
    except FileNotFoundError:
        print("No existing JSON file found. Starting new records.")
        return []
    except (json.JSONDecodeError, TypeError, KeyError) as error:
        print("Error reading JSON file:", error)
        return []

# Function to add student
def add_student(students):
    print("\n--- ADD STUDENT DETAILS ---")
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return
    for student in students:
        if student.student_id == student_id:
            print("Student ID already exists!")
            return
    name = input("Enter Student Name (Press Enter to skip): ").strip()
    if name == "":
        name = None
    while True:
        try:
            n = int(input("Enter number of subjects: "))
            if n > 0:
                break
            print("Enter at least one subject.")
        except ValueError:
            print("Enter a valid number.")
    subjects = {}
    for i in range(n):
        subject = input(f"Enter Subject {i + 1}: ").strip()
        while not subject or subject in subjects:
            print("Subject name cannot be empty or duplicated.")
            subject = input(f"Enter Subject {i + 1}: " ).strip()
        subjects[subject] = get_hours(subject)
    study_date = get_date()
    # Calculate total and average
    if all(value is not None for value in subjects.values()):
        total = sum(subjects.values())
        average = calculate_average(total, len(subjects))
        status = get_status(total)
    else:
        total = None
        average = None
        status = None

    student = Student(
        student_id,
        name,
        subjects,
        study_date,
        total,
        average,
        status
    )
    students.append(student)
    save_json(students)
    print("\nStudent record added successfully!")

# Function to display one student
def display_student(student):
    print("\nStudent ID:", student.student_id)
    print("Student Name:", student.name)
    print("Study Date:", student.study_date)
    print("\nSubject-wise Study Hours:")
    for subject, hours in student.subjects.items():
        print(subject, ":", hours)
    print("Total Hours:", student.total_hours)

    if student.average_hours is not None:
        print("Average Hours:", round(student.average_hours, 2))
    else:
        print("Average Hours: Not Available")
    print("Study Status:", student.status)
    print("-" * 50)
# Function to view all students
def view_students(students):
    print("\n--- ALL STUDENT RECORDS ---")
    if not students:
        print("No student records available.")
        return
    for student in students:
        display_student(student)

# Function to search student
def search_student(students):
    student_id = input("\nEnter Student ID to search: ").strip()
    for student in students:
        if student.student_id == student_id:
            print("\nStudent Found!")
            display_student(student)
            return
    print("Student record not found.")

# Function to update study hours
def update_student(students):
    student_id = input("\nEnter Student ID to update: ").strip()
    for student in students:
        if student.student_id == student_id:
            print("\nStudent Found!")
            for subject in student.subjects:
                student.subjects[subject] = get_hours(subject)
            student.study_date = get_date()
            if all(value is not None
                   for value in student.subjects.values()):
                student.total_hours = sum(
                    student.subjects.values()
                )
                student.average_hours = calculate_average(student.total_hours,len(student.subjects))

                student.status = get_status(student.total_hours )

            else:
                student.total_hours = None
                student.average_hours = None
                student.status = None
            save_json(students)
            print("\nStudent record updated successfully!")
            return
    print("Student record not found.")
# Function to delete student
def delete_student(students):
    student_id = input("\nEnter Student ID to delete: ").strip()
    for student in students:
        if student.student_id == student_id:
            students.remove(student)
            save_json(students)
            print("Student record deleted successfully!")
            return
    print("Student record not found.")

# Function to display class summary
def class_summary(students):
    if not students:
        print("No student records available.")
        return
    valid_students = [
        student for student in students
        if student.total_hours is not None
    ]
    print("\n--- CLASS SUMMARY ---")
    print("Total Students:", len(students))
    if not valid_students:
        print("No complete study-hour records available.")
        return
    total_hours = sum(student.total_hours for student in valid_students)
    average_hours = total_hours / len(valid_students)
    highest_student = max(valid_students,key=lambda student: student.total_hours )
    print("Students with complete hours:", len(valid_students))
    print("Total Study Hours:", total_hours)
    print("Class Average:", round(average_hours, 2))
    print("\nHighest Study Hours Student:")
    print("Name:", highest_student.name)
    print("Hours:", highest_student.total_hours)

# Function to display good students
def good_students(students):
    result = [
        student.name
        for student in students
        if student.status == "Good Study Schedule"
    ]
    print("\n--- GOOD STUDY SCHEDULE STUDENTS ---")

    if result:
        for name in result:
            print(name)
    else:
        print("No students found.")

# Function to export student records to CSV
def export_csv(students):
    if not students:
        print("No student records available to export.")
        return

    try:
        with open(CSV_FILE, "w", newline="") as file:

            fieldnames = [
                "Student_ID",
                "Name",
                "Subjects",
                "Study_Date",
                "Total_Hours",
                "Average_Hours",
                "Status"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for student in students:

                record = {
                    "Student_ID": student.student_id,
                    "Name": student.name,
                    "Subjects": json.dumps(student.subjects),
                    "Study_Date": student.study_date,
                    "Total_Hours": student.total_hours,
                    "Average_Hours": student.average_hours,
                    "Status": student.status
                }

                writer.writerow(record)

        print("Student dataset exported to CSV successfully!")

    except OSError as error:
        print("Error exporting CSV file:", error)


# Function to read and display CSV using Pandas
def view_csv_dataset():

    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- STUDENT DATASET FROM CSV ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("CSV file not found. Export the dataset first.")

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Error reading CSV file:", error)


# Function to identify and remove duplicate records
def remove_duplicates():
    try:
        df = pd.read_csv(CSV_FILE)
        print("\n--- DUPLICATE RECORD ANALYSIS ---")
        # Find duplicate Student IDs
        duplicates = df[df.duplicated(subset=["Student_ID"])]
        print("\nDuplicate Records:")
        print(duplicates)
        # Count duplicate records
        print("\nTotal Duplicate Records:",
              len(duplicates))
        # Remove duplicate Student IDs
        cleaned_df = df.drop_duplicates(
            subset=["Student_ID"],
            keep="first"
        )
        print("\n--- CLEANED DATASET ---")
        print(cleaned_df)
        print("\nRecords after removing duplicates:",
              len(cleaned_df))
    except FileNotFoundError:
        print("CSV file not found. Export dataset first.")


# Function to read and display JSON using Pandas
def view_json_dataset():

    try:
        df = pd.read_json(JSON_FILE)

        print("\n--- STUDENT DATASET FROM JSON ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("JSON file not found.")

    except (ValueError, TypeError) as error:
        print("Error reading JSON file:", error)


# Student Management submenu
def student_management_menu(students):

    while True:
        print("\n--- STUDENT MANAGEMENT ---")
        print("1. Add Student Details")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student Study Hours")
        print("5. Delete Student Record")
        print("6. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            break
        else:
            print("Invalid choice! Please select 1 to 6.")


# Data Management submenu
def data_management_menu(students):

    while True:
        print("\n--- DATA MANAGEMENT ---")
        print("1. Save Student Data to JSON")
        print("2. Load Student Data from JSON")
        print("3. Export Student Data to CSV")
        print("4. View CSV Dataset using Pandas")
        print("5. View JSON Dataset using Pandas")
        print("6. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            save_json(students)
        elif choice == "2":
            loaded_students = load_json()
            students.clear()
            students.extend(loaded_students)
        elif choice == "3":
            export_csv(students)
        elif choice == "4":
            view_csv_dataset()
        elif choice == "5":
            view_json_dataset()
        elif choice == "6":
            break
        else:
            print("Invalid choice! Please select 1 to 6.")


# Data Processing submenu
def data_processing_menu():
    while True:
        print("\n--- DATA PROCESSING ---")
        print("1. Identify and Analyze Duplicate Records")
        print("2. Back to Main Menu")
        choice = input("\nEnter your choice: ").strip()
        if choice == "1":
            remove_duplicates()
        elif choice == "2":
            break
        else:
            print("Invalid choice! Please select 1 or 2.")

# CO4 - Student Study Hours Line Chart
def student_study_hours_line_chart():
    # Read student records from JSON
    df = pd.read_json("students.json")
    # Select required columns
    df = df[["name", "total_hours"]]
    # Remove missing values
    df = df.dropna(subset=["name", "total_hours"])
    # Create line chart
    df.plot(x="name",
            y="total_hours",
            kind="line",
            marker="o",
            color="green",
            linewidth=2,
            label="Study Hours")
    plt.title("Student Study Hours")
    plt.xlabel("Student Names")
    plt.ylabel("Total Study Hours")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

# CO4 - Student Study Hours Bar Chart
"""def student_study_hours_bar_chart():
    # Read student records from JSON
    df = pd.read_json("students.json")
    # Select required columns
    df = df[["name", "total_hours"]]
    # Remove missing values
    df = df.dropna(subset=["name", "total_hours"])
    # Create bar chart using Pandas
    df.plot(x="name",
            y="total_hours",
            kind="bar",
            color="skyblue",
            edgecolor="black",
            legend=False)
    plt.title("Student Study Hours")
    plt.xlabel("Student Names")
    plt.ylabel("Total Study Hours")
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()"""
# Data Visualization submenu - CO4 will be implemented step by step
"""def data_visualization_menu():

    while True:
        print("\n--- DATA VISUALIZATION ---")
        print("CO4 visualization features will be added step by step.")
        print("1. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            break
        else:
            print("Invalid choice! Please select 1.")"""

# CO4 - Student Study Hours Bar Chart
def student_study_hours_bar_chart():

    # Read JSON file
    df = pd.read_json("students.json")
    # Select required columns
    df = df[["name", "total_hours"]]
    # Remove missing values
    df = df.dropna(subset=["name", "total_hours"])
    # Create bar chart
    ax = df.plot(x="name",
                 y="total_hours",
                 kind="bar",
                 color="skyblue",
                 edgecolor="black",
                 legend=False)

    plt.title("Student Study Hours")
    plt.xlabel("Student Names")
    plt.ylabel("Total Study Hours")
    # Display values above bars
    for bar in ax.patches:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2,
                height,
                str(height),
                ha="center",
                va="bottom")
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()

"""def pie_chart():
    subjects = ["Python", "Java", "Mathematics", "English"]
    study_hours = [10, 8, 6, 4]
    plt.figure(figsize=(7, 7))
    plt.pie(
        study_hours,
        labels=subjects,
        autopct='%1.1f%%',
        startangle=90
    )
    plt.title("Subject-wise Study Hours Distribution")
    plt.show()"""

def pie_chart(students):
    names = []
    study_hours = []
    for student in students:
        if student.total_hours is not None and student.total_hours > 0:
            names.append(student.name)
            study_hours.append(student.total_hours)
    if len(study_hours) == 0:
        print("No study hour data available!")
        return
    plt.figure(figsize=(7, 7))
    plt.pie(
        study_hours,
        labels=names,
        autopct='%1.1f%%',
        startangle=90
    )
    plt.title("Student-wise Study Hours Distribution")
    plt.show()

def student_study_hours_histogram(students):
    study_hours = []
    for student in students:
        if student.total_hours is not None:
            study_hours.append(student.total_hours)
    if len(study_hours) == 0:
        print("No study hour data available!")
        return
    plt.figure(figsize=(8, 5))
    plt.hist(study_hours, bins=5, edgecolor='black')
    plt.title("Student Study Hours Distribution")
    plt.xlabel("Study Hours")
    plt.ylabel("Number of Students")

    plt.grid(axis='y')

    plt.show()

def student_study_hours_scatter_plot(students):
    total_hours = []
    average_hours = []
    for student in students:
        if student.total_hours is not None and student.average_hours is not None:
            total_hours.append(student.total_hours)
            average_hours.append(student.average_hours)
    if len(total_hours) == 0:
        print("No study hour data available!")
        return
    plt.figure(figsize=(8, 5))
    plt.scatter(total_hours, average_hours)
    plt.title("Total Study Hours vs Average Study Hours")
    plt.xlabel("Total Study Hours")
    plt.ylabel("Average Study Hours")
    plt.grid(True)
    plt.show()


def student_study_hours_box_plot(students):
    study_hours = []
    for student in students:
        if student.total_hours is not None:
            study_hours.append(student.total_hours)
    if len(study_hours) == 0:
        print("No study hour data available!")
        return
    plt.figure(figsize=(7, 5))
    plt.boxplot(study_hours)
    plt.title("Student Study Hours Distribution")
    plt.ylabel("Total Study Hours")
    plt.xlabel("Students")
    plt.grid(axis='y')
    plt.show()

def student_study_hours_seaborn(students):
    names = []
    study_hours = []
    for student in students:
        if student.total_hours is not None:
            names.append(student.name)
            study_hours.append(student.total_hours)
    if len(study_hours) == 0:
        print("No study hour data available!")
        return
    plt.figure(figsize=(8, 5))
    sns.barplot(
        x=names,
        y=study_hours,
        palette="viridis",
        hue=names,
        legend=False
    )
    plt.title("Student Study Hours - Seaborn")
    plt.xlabel("Student Names")
    plt.ylabel("Total Study Hours")
    sns.despine()
    plt.show()

# Data Visualization submenu - CO4
def data_visualization_menu(students):
    while True:
        print("\n--- DATA VISUALIZATION ---")
        print("1. Student Study Hours - Line Chart" )
        print("2. Student Study Hours - Bar Chart")
        print("3. Student Study Hours - Pie Chart")
        print("4. Student Study Hours - Histogram Chart")
        print("5. Student Study Hours - Scatter Chart")
        print("6. Student Study Hours - Box Chart")
        print("7. Student Study Hours - Seaborn - Bar Plot")
        print("8. Back to Main Menu")
        choice = input("\nEnter your choice: ").strip()
        if choice == "1":
            student_study_hours_line_chart()
        elif choice == "2":
            student_study_hours_bar_chart()
        elif choice == "3":
            pie_chart(students)
        elif choice == "4":
            student_study_hours_histogram(students)
        elif choice == "5":
            student_study_hours_scatter_plot(students)
        elif choice == "6":
            student_study_hours_box_plot(students)
        elif choice == "7":
            student_study_hours_seaborn(students)
        elif choice == "8":
            break
        else:
            print("Invalid choice! Please select 1 to 8.")

# Class Summary and Reports submenu
def class_reports_menu(students):
    while True:
        print("\n--- CLASS SUMMARY AND REPORTS ---")
        print("1. Display Class Summary")
        print("2. Display Students with Good Study Schedule")
        print("3. Back to Main Menu")
        choice = input("\nEnter your choice: ").strip()
        if choice == "1":
            class_summary(students)
        elif choice == "2":
            good_students(students)
        elif choice == "3":
            break
        else:
            print("Invalid choice! Please select 1 to 3.")

# Main function
def main():

    # Load previous student records when the application starts
    students = load_json()

    while True:
        print("\n" + "=" * 55)
        print("              STUDENT DASHBOARD")
        print("          Student Study Pattern Tracker")
        print("=" * 55)

        print("1. Student Management")
        print("2. Data Management")
        print("3. Data Processing")
        print("4. Data Visualization")
        print("5. Class Summary and Reports")
        print("6. Exit")


        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            student_management_menu(students)
        elif choice == "2":
            data_management_menu(students)
        elif choice == "3":
            data_processing_menu()
        elif choice == "4":
            data_visualization_menu(students)
        elif choice == "5":
            class_reports_menu(students)
        elif choice == "6":
            print("\nThank you for using StudentDashBoard!")
            break
        else:
            print("Invalid choice! Please select 1 to 6.")


# Program execution
if __name__ == "__main__":
    main()
