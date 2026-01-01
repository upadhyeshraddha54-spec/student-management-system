students = {}

def add_student():
    roll = input("Enter roll number: ")
    name = input("Enter name: ")
    marks = input("Enter marks: ")
    students[roll] = {"name": name, "marks": marks}
    print("Student added successfully")

def view_students():
    if not students:
        print("No records found")
        return
    for roll, data in students.items():
        print(roll, data["name"], data["marks"])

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
