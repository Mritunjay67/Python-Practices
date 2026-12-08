a=int(input("Enter the number: "))
num=0
lar=None
smal=None
even=0
odd=0
x=0
while a>0:
    num1=a%10
    a=a//10
    num+=1
    x+=num1
    if num1%2==0:
        even+=1
    else:
        odd+=1
    if lar is None:
        lar = num1
        smal=num1
    else:
        if num1 > lar:
            lar=num1
        if num1 < smal:
            smal=num1

        
print(f" Digit count: {num}\n Sum: {x}\n Even Count: {even}\n Odd count: {odd}\n Largest: {lar} Smallest: {smal}")