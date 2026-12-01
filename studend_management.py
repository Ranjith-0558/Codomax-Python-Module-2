import json
import os

FILE_NAME = "students.json"

def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

def add_student():
    students = load_students()

    student = {
        "id": input("Enter ID: "),
        "name": input("Enter Name: "),
        "department": input("Enter Department: ")
    }

    students.append(student)
    save_students(students)

    print("Student Added Successfully")

def view_students():
    students = load_students()

    for student in students:
        print(student)

def update_student():
    students = load_students()
    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            student["name"] = input("Enter New Name: ")
            student["department"] = input("Enter New Department: ")

            save_students(students)
            print("Student Updated Successfully")
            return

    print("Student Not Found")

def delete_student():
    students = load_students()
    student_id = input("Enter Student ID: ")

    new_students = [
        student for student in students
        if student["id"] != student_id
    ]

    if len(new_students) == len(students):
        print("Student Not Found")
    else:
        save_students(new_students)
        print("Student Deleted Successfully")

while True:
    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
