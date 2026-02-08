import os
import shutil
import logging
import csv
import json
import threading
import pathlib
from datetime import datetime
from faker import Faker

BASE_DIR = pathlib.Path(__file__).parent.resolve()
SOURCE_DIR = BASE_DIR / "incoming_files"
DEST_DIR = BASE_DIR / "processed_data"

fake = Faker()
SOURCE_DIR.mkdir(parents=True, exist_ok=True)
for folder in ["sales", "logs", "errors"]:
    (DEST_DIR / folder).mkdir(parents=True, exist_ok=True)

for i in range(10):
    filename = SOURCE_DIR / f"sales_report_{i}.csv" 
    
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Customer", "Amount"])
        for _ in range(75000):
            writer.writerow([fake.uuid4(), fake.name(), fake.random_number(digits=3)])
    print(f"Generated {filename.name}")

for folder in ["sales", "logs", "errors"]:
    (DEST_DIR / folder).mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=BASE_DIR / "automation.log",
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

class FileProcessor:
    def __init__(self, file_path):
        self.file_path = pathlib.Path(file_path)
        self.extension = self.file_path.suffix.lower()

    def process(self):
        if self.extension == '.csv':
            self._handle_csv()
        elif self.extension == '.json':
            self._handle_json()
        elif self.extension == '.txt':
            self._handle_txt()
        else:
            logging.warning(f"Unknown file type: {self.file_path.name}")

    def _handle_csv(self):
        total_sales = 0.0
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    total_sales += float(row.get('Amount', 0))
            
            dest = DEST_DIR / "sales" / self.file_path.name
            shutil.move(str(self.file_path), str(dest))
            
            log_msg = f"Processed {self.file_path.name} | Total Sales: ${total_sales:.2f} | Moved to /sales"
            logging.info(log_msg)
            print(log_msg)
        except Exception as e:
            logging.error(f"Failed to process CSV {self.file_path.name}: {e}")

    def _handle_json(self):
        dest = DEST_DIR / "logs" / self.file_path.name
        shutil.move(str(self.file_path), str(dest))
        logging.info(f"Moved {self.file_path.name} to /logs")

    def _handle_txt(self):
        dest = DEST_DIR / "errors" / self.file_path.name
        shutil.move(str(self.file_path), str(dest))
        logging.info(f"Moved {self.file_path.name} to /errors")

def automate():
    print(f"Monitoring: {SOURCE_DIR}")
    files = [SOURCE_DIR / f for f in os.listdir(SOURCE_DIR) if (SOURCE_DIR / f).is_file()]
    
    if not files:
        print("No files found in incoming_files.")
        return

    threads = []
    for f_path in files:
        processor = FileProcessor(f_path)
        t = threading.Thread(target=processor.process)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("Automation complete.")

if __name__ == "__main__":
    automate()


