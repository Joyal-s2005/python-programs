with open("PYTHON-_PROGRAM-main/sample.txt","r") as f1,open("PYTHON-_PROGRAM-main/odd.txt","w") as f2:
     count=1
     for line in f1:
        if count%2!=0:
            f2.write(line)
        count+=1
print("odd line copied to odd.txt")
