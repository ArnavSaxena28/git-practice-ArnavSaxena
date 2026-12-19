import os

BASE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE, "GDG.txt")


def add(n):
    with open(FILE,"a") as f:
        for _ in range(n):
            name = input("enter name : ")
            roll = input("enter roll number : ")
            mark = int(input("enter marks : "))
            f.write(f"{roll},{name},{mark}\n")

def read():
    with open(FILE,"r") as f:
        lines = f.readlines()
    for i in lines:
        roll,name,mark = i.strip().split(',')
        print(roll," ",name," ",mark)

def search(key):
    with open(FILE,"r") as f:
        lines =  f.readlines()
    for line in lines:
        roll,name,mark = line.strip().split(",")
        if(roll == key):
            print(name," ",mark)
            break
    else:
        print("Roll number doesn't exist")

def avg():
    sum = 0
    with open(FILE,"r") as f:
        lines = f.readlines()
    for line in lines:
        roll,name,mark = line.strip().split(",")
        mark = int(mark)
        sum +=mark
    print("Average : ",sum/len(lines))
    

while(1):
    print('''
    ======MENU======
    1.Add student
    2.View all student
    3.Search by roll number
    4.Average score
    5.Exit 
    ''')
    ch = int(input("Enter the choice : "))

    if ch == 1:
        n = int(input("how many students? : "))
        add(n)
    elif ch == 2:
        read()
        pass
    elif ch == 3:
        r = input("Roll number : ")
        search(r)
    elif ch == 4:
        avg()
    elif ch == 5:
        break
    else:
        print("Invalid choice , again enter")
