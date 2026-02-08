import json
class Teacher:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.student_list = self.load_data()

    def load_data(self):
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_data(self):
        with open(self.filename, "w") as f:
            json.dump(self.student_list, f, indent=4)

    def add_student(self):
        while True:
            try:
                sid = input("Enter Student ID (Unique): ")
                if any(s['ID'] == sid for s in self.student_list):
                    print("Error: This ID is already taken!")
                    continue

                name = input("Enter student name: ")
                age = int(input("Enter student age: "))
                grade = input("Enter student grade: ")
                
                student = {
                    "ID": sid,
                    "Name": name,
                    "Age": age,
                    "Grade": grade
                }
                self.student_list.append(student)
                self.save_data()
                print(f"Student {name} added successfully.")
            except ValueError:
                print("Invalid input! Age must be a number.")
                continue

            if input("Add another? (y/n): ").lower() != 'y':
                break

    def view_all(self):
        if not self.student_list:
            return
        for s in self.student_list:
            print(f"ID: {s['ID']} | Name: {s['Name']} | Age: {s['Age']} | Grade: {s['Grade']}")

    def search_student(self):
        query = input("Enter Student ID or Name to search: ")
        found = [s for s in self.student_list if s['ID'] == query or s['Name'].lower() == query.lower()]
        
        if found:
            print("\nStudent(s) Found:")
            for s in found:
                print(s)
        else:
            print("No matching student found.")

    def update_student(self):
        sid = input("Enter the ID of the student to update: ")
        for student in self.student_list:
            if student["ID"] == sid:
                print(f"Updating record for {student['Name']}")
                try:
                    student["Age"] = int(input("Enter new age: "))
                    student["Grade"] = input("Enter new grade: ")
                    self.save_data()
                    print("Update successful.")
                    return
                except ValueError:
                    print("Update failed: Age must be a number.")
                    return
        print("Student ID not found.")

    def delete_student(self):
        sid = input("Enter the ID of the student to delete: ")
        initial_count = len(self.student_list)
        self.student_list = [s for s in self.student_list if s["ID"] != sid]
        
        if len(self.student_list) < initial_count:
            self.save_data()
            print(f"Student with ID {sid} deleted.")
        else:
            print("Student ID not found.")

t = Teacher()

while True:
    print("\n1. Add | 2. View All | 3. Search | 4. Update | 5. Delete | 6. Exit")
    choice = input("Select Option: ")
    
    if choice == "1": 
        t.add_student()
    elif choice == "2": 
        t.view_all()
    elif choice == "3": 
        t.search_student()
    elif choice == "4": 
        t.update_student()
    elif choice == "5": 
        t.delete_student()
    elif choice == "6": 
        break
    else: 
        print("Invalid choice.")


            