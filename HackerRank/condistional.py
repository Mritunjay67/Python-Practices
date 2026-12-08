number=int(input("Enter a number:"))
if number%2==0 :
    for i in range(number, 101):
        print(i)

else:
    for i in range(number,0,-1):
        print(i)