import json
import os

FILE_NAME = "students.json"

# Load data
def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)

# Save data
def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

# Add student
def add_student(data):
    try:
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))

        student = {
            "roll": roll,
            "name": name,
            "age": age,
            "marks": marks
        }

        data.append(student)
        save_data(data)
        print("✅ Student added successfully!")

    except ValueError:
        print("❌ Invalid input!")

# View students
def view_students(data):
    if not data:
        print("No records found.")
        return

    print("\n--- Student List ---")
    for s in data:
        print(f"Roll: {s['roll']}, Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}")

# Search student
def search_student(data):
    roll = input("Enter Roll Number to search: ")
    for s in data:
        if s["roll"] == roll:
            print("✅ Found:", s)
            return
    print("❌ Student not found")

# Update student
def update_student(data):
    roll = input("Enter Roll Number to update: ")
    for s in data:
        if s["roll"] == roll:
            print("Enter new details:")
            s["name"] = input("Name: ")
            s["age"] = int(input("Age: "))
            s["marks"] = float(input("Marks: "))
            save_data(data)
            print("✅ Updated successfully!")
            return
    print("❌ Student not found")

# Delete student
def delete_student(data):
    roll = input("Enter Roll Number to delete: ")
    for s in data:
        if s["roll"] == roll:
            data.remove(s)
            save_data(data)
            print("✅ Deleted successfully!")
            return
    print("❌ Student not found")

# Sort students
def sort_students(data):
    print("1. Sort by Name")
    print("2. Sort by Marks")
    choice = input("Enter choice: ")

    if choice == "1":
        sorted_data = sorted(data, key=lambda x: x["name"])
    elif choice == "2":
        sorted_data = sorted(data, key=lambda x: x["marks"], reverse=True)
    else:
        print("Invalid choice")
        return

    for s in sorted_data:
        print(s)

# Statistics
def statistics(data):
    if not data:
        print("No data available")
        return

    total = sum(s["marks"] for s in data)
    avg = total / len(data)
    highest = max(data, key=lambda x: x["marks"])
    lowest = min(data, key=lambda x: x["marks"])

    print(f"📊 Average Marks: {avg:.2f}")
    print(f"🏆 Highest: {highest}")
    print(f"📉 Lowest: {lowest}")

# Menu
def menu():
    data = load_data()

    while True:
        print("\n====== Student Management System ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Sort Students")
        print("7. Statistics")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student(data)
        elif choice == "2":
            view_students(data)
        elif choice == "3":
            search_student(data)
        elif choice == "4":
            update_student(data)
        elif choice == "5":
            delete_student(data)
        elif choice == "6":
            sort_students(data)
        elif choice == "7":
            statistics(data)
        elif choice == "8":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice!")

menu()
