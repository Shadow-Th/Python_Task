def attendance(student):
    while True:
        date =  input("Enter the date (DD-MM-YYYY): ")
        Student_name = input("Enter the student name: ")
        attendance_status = input("Enter attendance status (Present/Absent): ") 
        record = {
            "Date": date,
            "Student Name": Student_name,
            "Attendance Status": attendance_status }
        student.append(record)
        val = input("Add another student?" )
        if val == 'y':
            continue
        else:
            break
    for record in student:
        print(record)
student = []
attendance(student)