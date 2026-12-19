def avg(l):
    s = sum(l)
    return s/3


l = []
for i in range(0,3):
    x = int(input())
    l.append(x)
v = avg(l)
print("Average : ",v)