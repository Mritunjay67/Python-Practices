n=int(input("Enter the number: "))
a=1
d=0
if n<=1:
    print("Not Abundant")
else:
    while a<n:
        if n%a==0:
            d+=a
        a+=1
    if d>n:
        print("Abundant Number")
    else:
        print("Not Abundant")
print(d)
print(a)