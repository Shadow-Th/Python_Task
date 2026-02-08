import csv
import os

os.makedirs("incoming_files", exist_ok=True)
for i in range(10):
    with open(f"incoming_files/report_{i}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Product", "Amount"])
        # Writing ~60,000 rows to ensure size is > 5MB
        for row_id in range(65000):
            writer.writerow([row_id, "Widget", 10.5])