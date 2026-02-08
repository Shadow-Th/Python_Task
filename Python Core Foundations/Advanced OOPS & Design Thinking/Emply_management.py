from abc import ABC, abstractmethod
from datetime import datetime
import json

class Project:
    def __init__(self, project_name, deadline):
        self.project_name = project_name
        self.deadline = deadline
    
    def to_dict(self):
        return {"project_name": self.project_name, "deadline": self.deadline}

class Employee(ABC):
    def __init__(self, name, emp_id, base_salary):
        self.name = name
        self.emp_id = emp_id
        self.base_salary = base_salary
        self.attendance_log = []
        self.current_project = None  

    def __str__(self):
        return f"ID: {self.emp_id} | Name: {self.name} | Role: {type(self).__name__}"

    def assign_project(self, project_obj, supervisor):
        if isinstance(supervisor, (Manager, Ceo)):
            self.current_project = project_obj
            print(f"{type(supervisor).__name__} {supervisor.name} assigned {self.name} to {project_obj.project_name}")
        else:
            print(f"Access Denied: {supervisor.name}")

    def check_in(self):
        now = datetime.now()
        if now.weekday() >= 5:
            print("Today is the Weekend.")
            return
        self.attendance_log.append({"date": now.strftime("%Y-%m-%d"), "in": now.strftime("%H:%M:%S"), "out": None})
        print(f"{self.name} checked in at {now.strftime('%H:%M:%S')}")

    def check_out(self):
        now = datetime.now()
        if not self.attendance_log or self.attendance_log[-1]["out"] is not None:
            print("Error: No active check-in found.")
            return
        self.attendance_log[-1]["out"] = now.strftime("%H:%M:%S")
        print(f"{self.name} checked out at {now.strftime('%H:%M:%S')}")

    @abstractmethod
    def calculate_salary(self):
        pass

    def save_data(employees):
        with open("database.json", "w") as f:
            data = {eid: emp.to_dict() for eid, emp in employees.items()}
            json.dump(data, f, indent=4)
        print("Data saved successfully.")

    def load_data():
        try:
            with open("database.json", "r") as f:
                data = json.load(f)
                loaded_employees = {}
                for eid, info in data.items():
                    role = info["type"]
                    if role == "Ceo":
                        obj = Ceo(info["name"], info["emp_id"], info["base_salary"])
                    elif role == "Developer":
                        obj = Developer(info["name"], info["emp_id"], info["base_salary"], info["skill"])
                    elif role == "Manager":
                        obj = Manager(info["name"], info["emp_id"], info["base_salary"])
                    elif role == "Hr":
                        obj = Hr(info["name"], info["emp_id"], info["base_salary"])
                    obj.attendance_log = info["attendance_log"]
                    if info["project"]:
                        obj.current_project = Project(info["project"]["project_name"], info["project"]["deadline"])
                
                    loaded_employees[eid] = obj
                return loaded_employees
        except FileNotFoundError:
            return {}

    def to_dict(self):
        return {
        "type": type(self).__name__,
        "name": self.name,
        "emp_id": self.emp_id,
        "base_salary": self.base_salary,
        "attendance_log": self.attendance_log,
        "project": self.current_project.to_dict() if self.current_project else None,
        "skill": getattr(self, 'skill', None) 
    }

class Intern:
    def __init__(self, skill): 
        self.skill = skill
    def learn(self): 
        return f"Learning {self.skill}"

class Ceo(Employee):
    def calculate_salary(self):
        return self.base_salary + 20000 

class Developer(Employee, Intern):
    def __init__(self, name, emp_id, base_salary, skill):
        Employee.__init__(self, name, emp_id, base_salary)
        Intern.__init__(self, skill)
    def calculate_salary(self):
        return self.base_salary + 2000

class Manager(Employee):
    def calculate_salary(self):
        return self.base_salary + 5000

class Hr(Employee):
    def calculate_salary(self):
        return self.base_salary + 1000
    
credentials = {
    "boss": "ceo",
    "admin": "manager",
    "hr_user": "hr",
    "dev_user": "dev"
}

username = input("Username: ")
if username in credentials:
    active_role = credentials[username]
    print(f"Access Granted. Role: {active_role.upper()}")
else:
    print("Invalid User. Limited Guest Access.")
    active_role = "guest" 

employees = Employee.load_data()

while True:
    print(f"ACTIVE SESSION: {username} | ROLE: {active_role.upper()}")
    if active_role in ["ceo", "manager", "hr"]:
        print("1. Register Employee")
    print("2. Check-In | 3. Check-Out")
    if active_role in ["ceo", "manager"]:
        print("4. Assign Project")
    if active_role in ["ceo", "hr"]:
        print("5. Payroll Report")
    print("6. View Employees | 7. Exit")
    
    choice = input("\nSelect choice: ")

    if choice == "1":
        if active_role in ["ceo", "manager", "hr"]:
            name = input("Enter Name: ")
            eid = input("Enter ID: ")
            sal = float(input("Enter Base Salary: "))
            role_type = input("Role (Ceo/Dev/Manager/Hr): ").lower()
            if role_type == "ceo":
                employees[eid] = Ceo(name, eid, sal)
            elif role_type == "dev": 
                employees[eid] = Developer(name, eid, sal, input("Skill: "))
            elif role_type == "manager": 
                employees[eid] = Manager(name, eid, sal)
            elif role_type == "hr": 
                employees[eid] = Hr(name, eid, sal)
            print(f"Successfully registered {name}.")
            Employee.save_data(employees )
        else:
            print("Access Denied.")

    elif choice == "2":
        eid = input("Enter ID: ")
        if eid in employees: employees[eid].check_in()
        Employee.save_data(employees)

    elif choice =="3":
        eid = input("Enter ID")
        if eid in employees : employees[eid].check_out()
        Employee.save_data(employees)

    elif choice == "4":
        if active_role in ["ceo", "manager"]:
            auth_id = input("Your ID for Authorization: ")
            emp_id = input("Target Employee ID: ")
            if auth_id in employees and emp_id in employees:
                proj = Project(input("Project Name: "), input("Deadline: "))
                employees[emp_id].assign_project(proj, employees[auth_id])
                Employee.save_data(employees)
        else:
            print("Access Denied.")

    elif choice == "5":
        if active_role in ["ceo", "hr"]:
            for emp in employees.values():
                print(f"{emp.name} ({type(emp).__name__}): ${emp.calculate_salary()}")
        else:
            print("Access Denied.")

    elif choice == "6":
        for emp in employees.values():
            print(emp)

    elif choice == "7":
        Employee.save_data(employees)
        break