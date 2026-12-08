n=int(input("Enter the number: "))
a=n
total=0
i=1
while i<n:
    if n%i==0:
        total+=i
    i+=1

if total==a:
    print(f"{a} is equal to {total} ")
else :
    print(f"{a} not perfect {total}")
