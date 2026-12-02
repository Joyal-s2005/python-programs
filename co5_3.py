import csv
with open("PYTHON-_PROGRAM-main/students.csv","r")as f:
    content=csv.reader(f)
    for i in content:
        print(i)