n = int(input("Enter the year : "))

if n%400 == 0 :
    print("LEAP YEAR")
elif n%100 == 0 :
    print(" Not a LEAP YEAR")
elif n%4 == 0 :
    print("LEAP YEAR")
else:
    print(" Not a LEAP YEAR")