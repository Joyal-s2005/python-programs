import csv

student_data=[
    {
        "id":101,"name":"kessia","age":25
    },
    {
        "id":102,"name":"joyal","age":21
    },
    {
        "id":103,"name":"devika","age":20
    },
    {
        "id":103,"name":"akshara","age":22
    }
]

with open("PYTHON-_PROGRAM-main/student_details.csv","w",newline="")as f:
    fieldnames=["id","name","age"]
    writer=csv.DictWriter(f,fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(student_data)
with open("PYTHON-_PROGRAM-main/student_details.csv","r")as f1:
    content=csv.reader(f1)
    for i in content:
        print(i)


    