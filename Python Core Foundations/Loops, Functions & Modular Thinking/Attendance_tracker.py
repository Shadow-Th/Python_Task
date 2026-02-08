from datetime import datetime
students_data = []
cal = ["01-02-2026", "02-02-2026", "03-02-2026"]
class Student:
    def mark_attendance(self):
        now = datetime.now()
        current_date = datetime.now().strftime("%d-%m-%Y")
        if not (now.weekday() >= 5) or current_date in cal: 
            student_name = input("Enter the student name: ")
            student_id = input("Enter your student id")
            attendance_status = input("Enter attendance status (Present/Absent): ") 
            record = {
            "Date": current_date,
            "Student Name": student_name,
            "Student Id" :student_id,
            "Attendance Status": attendance_status 
            }
            students_data.append(record)
        else:
            print("It is an holiday")

class Teacher:   
    def set_calendar(self):
        new_date = input("Enter date (DD-MM-YYYY): ")
        if new_date not in cal:
            cal.append(new_date)
            print(f"Date {new_date}.")

    def view_attendance(self):
        search_date = input("Enter the date")
        if search_date not in cal:
            print("It is an holiday")
        daily_rec = [i for i in students_data if i["Date"]==search_date]
        present = sum(1 for i in daily_rec if i["Attendance Status"]=="Present")
        absent = len(daily_rec) - present
        if not daily_rec:
            print("No date found")
            return
        for i in daily_rec:
            print(f"Student: {i['Student Name']} {i['Attendance Status']}")
        print(f"P:{present}, AB: {absent} ")

    def search_attendance(self):
        search = input("\nEnter student id or name: ")
        found = False
        for record in students_data:
            if record["Student Id"] == search or record["Student Name"] == search:
                print(f"Name: {record['Student Name']} Status: {record['Attendance Status']}")
                found = True    
        if not found:
            print("No records found for that date.")


def main():
    stu = Student()
    teach =  Teacher()
    while True:
        n = int(input("Enter 1 to mark\n Enter 2 to view attendance\n Enter 3 to search a student's attendance\n  Enter 4 to set date \n Enter 5 to quit\n"))
        if n == 1:
            stu.mark_attendance()
        elif n == 2:
            teach.view_attendance()
        elif n == 3:
            teach.search_attendance()
        elif n == 4:
            teach.set_calendar()
        else:
            break
        
if __name__ == "__main__":
    main()

