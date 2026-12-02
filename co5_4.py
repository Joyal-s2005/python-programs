import csv
with open("PYTHON-_PROGRAM-main/students.csv","r")as f:
    data=csv.reader(f)
    for i in data:
        print(i[1])

