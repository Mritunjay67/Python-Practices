n=145
temp=n
d=0

print("temp",temp)
while temp>0:
    digit=temp%10
    d+=digit
    temp=temp//10
a=n%d
print("digit",digit)
print("n",n)
print("d",d)
print("a",a)

if a==0:
    print("Harshed")
else:
    print("Not harshad")