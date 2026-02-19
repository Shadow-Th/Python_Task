import os, shutil, csv, json, logging
from abc import ABC, abstractmethod
from concurrent.futures import ThreadPoolExecutor
from openpyxl import load_workbook

logging.basicConfig(
    filename="classification.log",
    level=logging.INFO,
    format="%(levelname)s | %(asctime)s | %(message)s"
)
logger = logging.getLogger("Classification")

class FileProcessor(ABC):
    def __init__(self, file_path, output_dir):
        self.file_path = file_path
        self.filename = os.path.basename(file_path)
        self.output_dir = output_dir

    @abstractmethod
    def process(self):
        pass
    
    def move_file(self, category_name):
        destination = os.path.join(self.output_dir, category_name)
        os.makedirs(destination, exist_ok=True)
        try:
            shutil.move(self.file_path, os.path.join(destination, self.filename))
            logger.info(f"Moved {self.filename} to {category_name}")
        except Exception as e:
            logger.error(f"Error moving {self.filename}: {e}")

class CSVProcessor(FileProcessor):
    def process(self):
        try:
            with open(self.file_path, newline="", encoding="utf-8") as file:
                csv.DictReader(file)
            self.move_file("Structured")
            logger.info(f"Classified CSV {self.filename} as Structured")
        except Exception:
            self.move_file("Errors")

class JSONProcessor(FileProcessor):
    def process(self):
        try:
            with open(self.file_path, encoding="utf-8") as file:
                json.load(file)
            self.move_file("Semi-Structured")
            logger.info(f"Classified JSON {self.filename} as Semi-Structured")
        except Exception:
            self.move_file("Errors")

class ExcelProcessor(FileProcessor):
    def process(self):
        try:
            wb = load_workbook(self.file_path, read_only=True)
            wb.close()
            self.move_file("Structured")
            logger.info(f"Classified Excel {self.filename} as Structured")
        except Exception:
            self.move_file("Errors")

class TextProcessor(FileProcessor):
    def process(self):
        self.move_file("Unstructured")
        logger.info(f"Classified TEXT {self.filename} as Unstructured")

class ImageProcessor(FileProcessor):
    def process(self):
        self.move_file("Unstructured")
        logger.info(f"Classified IMAGE {self.filename} as Unstructured")

def get_processor(file_path, output_dir):
    ext = file_path.lower()
    if ext.endswith(".csv") or ext.endswith(".log"):
        return CSVProcessor(file_path, output_dir)
    elif ext.endswith(".json"):
        return JSONProcessor(file_path, output_dir)
    elif ext.endswith(".xlsx"):
        return ExcelProcessor(file_path, output_dir)
    elif ext.endswith(".txt"):
        return TextProcessor(file_path, output_dir)
    elif ext.endswith((".png", ".jpg", ".jpeg", ".webp")):
        return ImageProcessor(file_path, output_dir)
    return None

class FileClassification:
    def __init__(self, input_dir, output_dir):
        self.input_dir = input_dir
        self.output_dir = output_dir

    def scan_files(self):
        if not os.path.exists(self.input_dir):
            os.makedirs(self.input_dir)
            return []
        return [
            os.path.join(self.input_dir, f)
            for f in os.listdir(self.input_dir)
            if os.path.isfile(os.path.join(self.input_dir, f))
        ]
    
    def handle_file(self, file_path):
        processor = get_processor(file_path, self.output_dir)
        if processor:
            processor.process()
        else:
            logger.warning(f"No processor found for: {os.path.basename(file_path)}")

    def run(self):
        files = self.scan_files()
        logger.info(f"Found {len(files)} files to classify.")
        if not files:
            print("No files to process.")
            return
        with ThreadPoolExecutor(max_workers=4) as executor:
            executor.map(self.handle_file, files)
        print(f"Done")
        logger.info("Classification cycle completed.")

if __name__ == "__main__":
    IN_DIR = "files"          
    OUT_DIR = "classified_data" 
    service = FileClassification(input_dir=IN_DIR, output_dir=OUT_DIR)
    service.run()