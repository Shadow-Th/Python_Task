import os
file_name = "student_management.txt"
def add_student():
    roll = input("Enter student roll number: ")
    name = input("Enter student name: ")    
    age = input("Enter student age: ")
    grade = input("Enter student grade: ")
    with open(file_name, "a") as file:
        file.write(f"{roll},{name},{age},{grade}\n")

def view_students():
    if not os.path.exists(file_name):
        print("No file found")
        return
    with open(file_name, "r") as file:
        students= file.readlines()
        for student in students:
            print(student.strip().split(",")) 

def search_student():
    search_stu = input("Enter roll number to search: ")
    with open(file_name, "r") as file:
        students = file.readlines()
        for student in students:
            roll, name, age, grade = student.strip().split(",")
            if roll == search_stu:
                print(f"Student found: {student.strip().split(',')}")
                return
            else :
                print("Student not found.")
    
def delete_student():
    del_stu = input("Enter roll number to delete: ")
    with open(file_name, "r") as file:
        students = file.readlines()
    with open(file_name, "w") as file:
        for student in students:
            roll, name, age, grade = student.strip().split(",")
            if roll != del_stu:
                file.write(student)
            else:
                print(f"Student with roll number {del_stu} deleted.")

while True:
    n = int(input("Enter 1 to add student \n"
                  "Enter 2 to view students \n" 
                    "Enter 3 to search student \n"
                    "Enter 4 to delete student \n"
                    "Enter 5 to exit \n"))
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