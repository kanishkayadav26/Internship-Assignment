import os

FILE_NAME = "students.txt"

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{roll},{name}\n")

    print("Student added successfully.")

def view_students():
    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as file:
        records = file.readlines()

    if not records:
        print("No records found.")
        return

    print("\nStudent Records:")
    for record in records:
        roll, name = record.strip().split(",")
        print(f"Roll No: {roll} | Name: {name}")

def search_student():
    roll_search = input("Enter roll number to search: ")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    found = False

    with open(FILE_NAME, "r") as file:
        for line in file:
            roll, name = line.strip().split(",")
            if roll == roll_search:
                print(f"Found: Roll No: {roll}, Name: {name}")
                found = True
                break

    if not found:
        print("Student not found.")

while True:
    print("\n--- Student Record Manager ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")