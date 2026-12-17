# Student Management System

students = []

# Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    elif marks >= 40:
        return "E"
    else:
        return "Fail"


# Function to add student
def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    branch = input("Enter Branch (BSc/BCA/BBA): ").upper()

    if branch not in ["BSC", "BCA", "BBA"]:
        print("Invalid branch!")
        return

    try:
        marks = float(input("Enter Marks (0-100): "))
    except ValueError:
        print("Invalid marks!")
        return

    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100.")
        return

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    grade = calculate_grade(marks)

    student = {
        "id": student_id,
        "name": name,
        "branch": branch,
        "marks": marks,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!")


# Function to display students
def display_students():
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")

    for student in students:
        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])
        print("Grade:", student["grade"])
        print("------------------------")


# Main menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice! Try again.")