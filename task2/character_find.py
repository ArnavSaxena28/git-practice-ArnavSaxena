s = input("Enter string : ")
c = input("Enter character to counted : ")
cnt = 0
for i in s:
    if(i==c):
        cnt+=1
print(cnt)