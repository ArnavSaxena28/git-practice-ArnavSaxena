def add():
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print("SUM :",a+b)
def diff():
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print("DIFFERENCE :",a-b)
def mult():
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print("MULTIPLICATION :",a*b)
def div():
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    print("DIVISION :",a/b)

while(1):
    print('''
    ======MENU======
    1.ADD
    2.SUBTARCT
    3.MULTIPLY
    4.DIVIDE
    5.EXIT
    ''')
    ch = int(input("Enter choice : "))
    if(ch == 1):
        add()
    elif (ch == 2):
        diff()
    elif (ch == 3):
        mult()
    elif (ch == 4):
        div()
    elif (ch == 5):
        print("Program terminating...")
        break
    else:
        print("Invalid choice , again enter")
    