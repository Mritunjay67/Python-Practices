n=145
a=n
total=0
while n>0:
    digit=n%10
    n=n//10
    fact=1
    i=1
    while i<=digit:
        
        fact=fact*i
        i+=1
    total+=fact
print({total})
if total==a:
    print("Strong Number")
else:
    print("Not Strong number")