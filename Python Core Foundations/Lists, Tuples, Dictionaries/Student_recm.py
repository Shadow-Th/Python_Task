student_list= []

while True:
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    grade = input("Enter student grade: ")
    student = {
        "Name": name,
        "Age": age,
        "Grade": grade
    }
    student_list.append(student)
    val = input("Do you want to add another student?: ").strip()
    if val != 'y':
        break

search_student = input("Enter the name of the student to search: ")
for student in student_list:
    if student.get("Name") == search_student:
        print("Student found:")
        print(student)
        break
if student.get("Name") != search_student:
    print("Student not found.")
update_student = input("Enter the name of the student to update: ")
for student in student_list:
    if student.get("Name") == update_student:
        new_age = int(input("Enter new age: "))
        new_grade = input("Enter new grade: ")
        student["Age"] = new_age
        student["Grade"] = new_grade
        print("Student record updated:")
        print(student)
        break
delete_student = input("Enter the name of the student to delete: ")
for student in student_list:
    if student.get("Name") == delete_student:
        student_list.remove(student)
        print(f"Student {delete_student} deleted.")
        break