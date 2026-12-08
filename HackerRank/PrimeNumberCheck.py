a=int(input("Enter a any number to check prime: "))
num=0  
i=1  
while i<=a:
    if a%i==0:
        num +=1
    i+=1

if num ==2:
    print(f"{a} is Prime")
else :
    print(f"{a} is not prime")      