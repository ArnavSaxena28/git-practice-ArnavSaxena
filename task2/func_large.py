def largest(x,y,z):
    if(x>=y and x>=z):
        print(x)
    elif(y>x and y>z):
        print(y)
    else:
        print(z)


a = int(input("Enter 1st number : "))
b = int(input("Enter 2nd number : "))
c = int(input("Enter 3rd number : "))
largest(a,b,c)