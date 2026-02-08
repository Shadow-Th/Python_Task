import os, json
current_dir = os.path.dirname(os.path.abspath(__file__))
file_name = os.path.join(current_dir, "student_management.json")
os.makedirs(os.path.dirname(file_name), exist_ok=True)

def load_data():
    if not os.path.exists(file_name):
        return []
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []
    
def save_data(data):
    with open(file_name, "w") as file:
        json.dump(data, file, indent=4)
    
def add_student():
    students =  load_data()
    try:
        roll = input("Enter student roll number: ")
        name = input("Enter student name: ") 
        age = int(input("Enter student age: "))
        grade = input("Enter student grade: ")
        student = {
            "roll": roll,
            "name": name,
            "age": age,
            "grade": grade}
        students.append(student)
        save_data(students)
        print("Student added successfully.")
    except ValueError:
        print("Error: Age must be a valid number.")
    except PermissionError:
        print("Error: Permission denied when writing to file.")

def view_students():
    try:
        students =  load_data()
        if not students:
            print("The file is empty.")
            return
        for student in students:
            print(student) 
    except FileNotFoundError:
        print(f"Error: '{file_name}' does not exist yet.")

def search_student():
    try:
        students = load_data
        search_stu = input("Enter roll number to search: ")
        found = False
        for student in students:
            if student["roll"] == search_stu:
                print(f"Student found: {student.strip()}")
                found = True
                break
        if not found:
            print("Student not found.")
    except FileNotFoundError:
        print("Error: No data file found to search.")

def delete_student():
    try:
        students = load_data()
        del_stu = input("Enter roll number to delete: ")
        found = False
        c = len(students)
        students = [student for student in students if student["roll"]!=del_stu]
        if len(students) < c:
            print(f"Student with roll number {del_stu} deleted.")
        else:
            print("Roll number not found.")
    except FileNotFoundError:
        print("Error: file not found.")
while True:
    print("1. Add Student\n2. View Students\n3. Search Student\n4. Delete Student\n5. Exit")
    
    try:
        n = int(input("Enter choice: "))
        if n == 1:
            add_student()   
        elif n == 2:
            view_students()
        elif n == 3:
            search_student()
        elif n == 4:
            delete_student()
        elif n == 5:
            break
        else:
            print("Please enter a number between 1 and 5.")
    except ValueError:
        print("Value Error.")