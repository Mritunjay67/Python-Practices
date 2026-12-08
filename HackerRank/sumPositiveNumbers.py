numbers=list(map(int,input("Enter the numbers : ").split()))
def sum_positive(numbers):
    total=0
    for num in numbers:
        if num>0:
            total+=num
    return total

result=sum_positive(numbers)
print("sum of positive numbers are: ",result)