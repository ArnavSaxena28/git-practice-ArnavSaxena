def prime(n):
    if n<2:
        return False
    for i in range(2,n):
        if(n%i==0):
            return False
    else:
        return True

n = int(input("Enter the number : "))
t = prime(n)
if(t):
    print("Prime number")
else:
    print("Not a prime number")