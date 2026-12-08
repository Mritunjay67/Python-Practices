even=0
odd=0
sum_num=0
num=0
maximum=None
minimum=None

a = int(input("Enter the number: "))
for i in range(1,11):
    num=a*i
    print(f"{a}x{i}= ",num)

    if num%2==0:
        even += 1
    else:
        odd += 1

    
    sum_num += num
    
    if maximum is None:
        maximum = num
        minimum = num
    else:

        if num > maximum:
            maximum=num
        if num < minimum:
            minimum=num


print(f"Count Even: ",even)
print(f"Count Odd: ",odd)
print(f"Total sum: ",sum_num)
print(f"Maximum: ",maximum)
print(f"Minimum: ",minimum)
