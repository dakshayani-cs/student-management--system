# Student Management System (Basic)
students = {}

def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    students[name] = age
    print("Student added successfully!")

def view_students():
    for name, age in students.items():
        print(f"Name: {name}, Age: {age}")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
