numbers=list(map(int, input("Enter the Numbers: ").split()))
def count_positive(numbers):
    count=0
    d=0
    for num in numbers:
        if num>0:
            count+=1
            d+=num
    return count,d

def count_negative(numbers):
    count=0
    d=0
    for num in numbers:
        if num<0:
            count+=1
            d+=num
    return count,d

def count_zero(numbers):
    count=0
    for num in numbers:
        if num==0:
            count+=1
    return count
result1=count_zero(numbers)

result2=count_negative(numbers)

result3=count_positive(numbers)

print(result1, result2, result3)