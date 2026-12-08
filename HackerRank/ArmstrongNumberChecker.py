a=int(input("Enter the number: "))
b=a
d=b
digits=0
digit_count=0
while a>0:
    digit=a%10
    digit_count+=1
    a=a//10

while b>0:
    digit =b%10
    c=digit**digit_count
    digits+=c
    b=b//10

if digits==d:
    print(f"{d} is Armstrong")
else:
    print(f"{d} is not Armstrong")