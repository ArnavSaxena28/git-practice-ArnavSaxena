l = []
for i in range(0,10):
    x = input()
    l.append(x)
key = input("Enter name to searched : ")
for j in l:
    if(j==key):
        print(key,"Found at",l.index(j))
        break
else:
    print("Key not found")