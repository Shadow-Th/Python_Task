from datetime import datetime
def attendance(student_list):
    current_date = datetime.now().strftime("%d-%m-%Y")
    print(f"Recording attendance for: {current_date}")
    while True:
        student_name = input("Enter the student name: ")
        attendance_status = input("Enter attendance status (Present/Absent): ") 
        
        record = {
            "Date": current_date,
            "Student Name": student_name,
            "Attendance Status": attendance_status 
        }
        student_list.append(record)
        val = input("Add another student? (y/n): ").lower()
        if val != 'y':
            break

def search_attendance(student_list):
    search_date = input("\nEnter the date to search (DD-MM-YYYY): ")
    found = False
    for record in student_list:
        if record["Date"] == search_date:
            print(f"Name: {record['Student Name']} | Status: {record['Attendance Status']}")
            found = True    
    if not found:
        print("No records found for that date.")
students_data = []
attendance(students_data)
search_attendance(students_data)