a=int(input("Enter the number: "))
b=a
rev=0
while a>0:
    num=a%10
    rev=(rev*10)+num
    a=a//10

print("Reverse: ",b)    
print("Reverse: ",rev)

if b == rev:
    print("Result:palindrome")
else:
    print("Result: not palindrome")