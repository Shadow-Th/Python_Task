import logging
import threading
import time
import json
import os
from datetime import datetime
from zoneinfo import ZoneInfo
from plyer import notification
from dotenv import load_dotenv

load_dotenv()

APP_TZ = os.getenv("APP_TIMEZONE", "UTC")
LOG_PATH = os.getenv("LOG_FILE_PATH", "task.log")
DB_PATH = os.getenv("DATABASE_PATH", "tasks.json")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL_SECONDS", 30))

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class Task:
    def __init__(self, des, due_date_str, notified=False, is_completed=False):
        self.des = des
        self.notified = notified
        self.is_completed = is_completed
        try:
            if isinstance(due_date_str, str):
                naive_date = datetime.strptime(due_date_str, "%Y-%m-%d %H:%M")
                self.due_date = naive_date.replace(tzinfo=ZoneInfo(APP_TZ))
                logging.info(f"TASK CREATED: {self.des} | Due: {self.due_date}")
            else:
                self.due_date = due_date_str
        except Exception as e:
            logging.error(f"Failed to parse date: {e}")
            raise

    def to_dict(self):
        return {
            "des": self.des,
            "due_date": self.due_date.strftime("%Y-%m-%d %H:%M"),
            "notified": self.notified,
            "is_completed": self.is_completed
        }

    def __str__(self):
        status = " [DONE]" if self.is_completed else " [OPEN]"
        formatted_date = self.due_date.strftime("%Y-%m-%d %H:%M")
        return f"{status} {self.des} | Due: {formatted_date}"



def save_tasks(task_list):
    try:
        with open(DB_PATH, "w") as f:
            json.dump([t.to_dict() for t in task_list], f, indent=4)
    except Exception as e:
        logging.error(f"Save Error: {e}")

def load_tasks():
    if not os.path.exists(DB_PATH):
        return []
    try:
        with open(DB_PATH, "r") as f:
            data = json.load(f)
            return [Task(d['des'], d['due_date'], d['notified'], d.get('is_completed', False)) for d in data]
    except Exception as e:
        logging.error(f"Load Error: {e}")
        return []

tasks = load_tasks()

def notification_checker():
    while True:
        now = datetime.now(ZoneInfo(APP_TZ))
        changed = False
        for t in tasks:
            time_diff = t.due_date - now
            if 0 <= time_diff.total_seconds() <= 600 and not t.notified and not t.is_completed:
                notification.notify(
                    title="Task Reminder!",
                    message=f"Upcoming: {t.des}",
                    app_name="Task Manager Pro",
                    timeout=10
                )
                t.notified = True
                changed = True
        
        if changed:
            save_tasks(tasks)
        time.sleep(CHECK_INTERVAL)

threading.Thread(target=notification_checker, daemon=True).start()

while True:
    print("1. Create Task")
    print("2. View All Tasks")
    print("3. Edit Task")
    print("4. Mark Task as Completed")
    print("5. Remove Task")
    print("6. Exit")
    
    choice = input("\nAction: ")

    if choice == "1": 
        desc = input("Task Description: ")
        date_input = input("Due Date (YYYY-MM-DD HH:MM): ")
        try:
            tasks.append(Task(desc, date_input))
            save_tasks(tasks)
            print("Task created successfully.")
        except:
            print("Error: Format must be YYYY-MM-DD HH:MM")

    elif choice == "2": 
        if not tasks:
            print("No tasks found.")
        else:
            logging.info(f"USER ACTION: Viewed all tasks (Count: {len(tasks)})")
            for idx, t in enumerate(tasks):
                print(f"{idx}. {t}")

    elif choice == "3": 
        if not tasks: continue
        for idx, t in enumerate(tasks): print(f"{idx}. {t}")
        try:
            idx = int(input("Select task index to edit: "))
            tasks[idx].des = input("New Description: ")
            new_date = input("New Date (YYYY-MM-DD HH:MM): ")
            tasks[idx].due_date = datetime.strptime(new_date, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(APP_TZ))
            tasks[idx].notified = False 
            save_tasks(tasks)
            print("Task updated.")
        except:
            print("Failed to update.")

    elif choice == "4": 
        if not tasks: continue
        for idx, t in enumerate(tasks): 
            if not t.is_completed: print(f"{idx}. {t}")
        try:
            idx = int(input("Index to mark as completed: "))
            tasks[idx].is_completed = True
            tasks[idx].notified = True 
            logging.info(f"TASK COMPLETED: {tasks[idx].des} (ID: {idx})")
            save_tasks(tasks)
            print("Status updated to completed.")
        except:
            print("Invalid index.")

    elif choice == "5": 
        if not tasks: continue
        for idx, t in enumerate(tasks): print(f"{idx}. {t}")
        try:
            idx = int(input("Index to delete: "))
            removed = tasks.pop(idx)
            save_tasks(tasks)
            print(f"Removed: {removed.des}")
        except:
            print("Invalid index.")

    elif choice == "6": 
        save_tasks(tasks)
        break