s = input("Enter string : ")
l = ['a','e','i','o','u','A','E','I','O','U']
count = 0
for i in range(0,len(s)):
    if s[i] in l:
        count+=1
print(count)