import os
import csv
import json
import random
from openpyxl import Workbook
from PIL import Image

BASE_DIR = "files"
NUM_FILES = 1
os.makedirs(BASE_DIR, exist_ok=True)

def generate_test_data():
    for i in range(NUM_FILES):
        path = os.path.join(BASE_DIR, f"sales_{i}.csv")
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["OrderID", "Amount"])
            for j in range(100):
                writer.writerow([j, round(random.uniform(10, 1000), 2)])

    for i in range(NUM_FILES):
        path = os.path.join(BASE_DIR, f"user_logs_{i}.json")
        data = [{"id": j, "event": "click"} for j in range(50)]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    for i in range(NUM_FILES):
        wb = Workbook()
        ws = wb.active
        ws.append(["product_id", "cost"])
        ws.append([101, 25.50])
        wb.save(os.path.join(BASE_DIR, f"product_{i}.xlsx"))

    img = Image.new('RGB', (100, 100), color=(random.randint(0,255), 0, 0))
    img.save(os.path.join(BASE_DIR, "product_image.png"))
    with open(os.path.join(BASE_DIR, "system.log"), "w") as f:
        f.write("INFO: System started successfully\nERROR: Connection timeout")

    print(f"Done")

if __name__ == "__main__":
    generate_test_data()