max=None
min=None
pos=0
neg=0
sum_even=0
sum_odd=0
even=0
odd=0
zero=0
for i in range(1,11):
    num=int(input(f"Enter the number {i}: "))

    if num % 2==0:
        even+=1
        sum_even += num
    else :
         odd+=1
         sum_odd += num
        
    if num>0:
        pos+=1
    elif num<0:
        neg+=1
    else :
        zero+=1

    if max is None:
        max=num
        min=num
    else :
        if num > max:
            max=num
        if num < min:
            min=num

print("Operation \t Result")
    
print("count even: \t",even)
print("Sum of even: \t",sum_even)

print("Positive count: \t",pos)
print("negative count: \t",neg)
print("Count Zero: \t",zero)
        
print("Count odd: \t",odd)
print("Sum of odd: \t",sum_odd)
print("Maximum: \t",max)
print("Minimum: \t",min)