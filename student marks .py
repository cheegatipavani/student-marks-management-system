# Student Marks Management System

students = {}

# Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

# Add student
def add_student():
    name = input("Enter student name: ")

    if name in students:
        print("Student already exists!")
        return

    marks = float(input("Enter marks: "))
    students[name] = marks
    print("Student added successfully.")

# View all students
def view_students():
    if not students:
        print("No student records found.")
        return

    print("\n------ Student Records ------")
    print("{:<20} {:<10} {:<10}".format("Name", "Marks", "Grade"))

    for name, marks in students.items():
        grade = calculate_grade(marks)
        print("{:<20} {:<10} {:<10}".format(name, marks, grade))

# Search student
def search_student():
    name = input("Enter student name to search: ")

    if name in students:
        marks = students[name]
        grade = calculate_grade(marks)

        print("\nStudent Found")
        print("Name :", name)
        print("Marks:", marks)
        print("Grade:", grade)
    else:
        print("Student not found.")

# Update marks
def update_student():
    name = input("Enter student name to update: ")

    if name in students:
        new_marks = float(input("Enter new marks: "))
        students[name] = new_marks
        print("Marks updated successfully.")
    else:
        print("Student not found.")

# Delete student
def delete_student():
    name = input("Enter student name to delete: ")

    if name in students:
        del students[name]
        print("Student deleted successfully.")
    else:
        print("Student not found.")

# Class statistics
def class_statistics():
    if not students:
        print("No student records available.")
        return

    marks_list = list(students.values())

    average = sum(marks_list) / len(marks_list)

    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)

    highest_student = max(students, key=students.get)
    lowest_student = min(students, key=students.get)

    print("\n------ Class Statistics ------")
    print(f"Total Students : {len(students)}")
    print(f"Average Marks  : {average:.2f}")
    print(f"Highest Marks  : {highest_marks} ({highest_student})")
    print(f"Lowest Marks   : {lowest_marks} ({lowest_student})")

# Main menu
def main():
    while True:
        print("\n")
        print("=" * 40)
        print(" STUDENT MARKS MANAGEMENT SYSTEM ")
        print("=" * 40)
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Class Statistics")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            class_statistics()

        elif choice == "7":
            print("Thank you for using the system.")
            break

        else:
            print("Invalid choice. Please enter 1-7.")

# Run program
main()