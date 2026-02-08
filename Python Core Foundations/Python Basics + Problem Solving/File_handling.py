'''file = open('example.txt', 'r')
content = file.read()
print(len(content.split()))
line_count = len(content.splitlines())
print(line_count)'''

'''file=open('example.txt','r')
content =file.read()
if content is None:
    print("File is empty")
space = 0
newline = 1
for i in range(len(content)):
    if content[i]==" ":
        space +=1
    elif content[i]=="\n":
        newline +=1
        space +=1
print(space, newline)'''

import json
import csv
import os
from docx import Document 

def analyze_file(filename):
    if not os.path.exists(filename):
        print(f"File {filename} missing. Creating sample")
        ext = os.path.splitext(filename)[1].lower()
        if ext == '.json':
            sample = [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]
            with open(filename, 'w') as f: json.dump(sample, f)
        elif ext == '.csv':
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerows([["ID", "Name"], ["1", "Alice"], ["2", "Bob"]])
        elif ext == '.docx':
            doc = Document()
            doc.add_paragraph("Sample line one.")
            doc.add_paragraph("Sample line two.")
            doc.save(filename)
    ext = os.path.splitext(filename)[1].lower()
    if ext == '.json':
        with open(filename, 'r') as f:
            data = json.load(f)
            lines, words = len(data), sum(len(obj.values()) for obj in data)
    elif ext == '.csv':
        with open(filename, 'r') as f:
            data = list(csv.reader(f))
            lines, words = len(data), sum(len(row) for row in data)
    elif ext == '.docx':
        doc = Document(filename)
        lines = len(doc.paragraphs)
        words = sum(len(p.text.split()) for p in doc.paragraphs)
    else:
        print(f"Format {ext} not supported.")
        return
    print(f"Analysis for {filename}:")
    print(f"Lines/Records: {lines} | Words/Values: {words}\n")


analyze_file("file_handling.json")
analyze_file("file_handling.csv")
analyze_file("file_handling.docx")