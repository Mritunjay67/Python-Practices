numbers=list(map(int, input("Enter numbers separated by commas1: ").split()))
def count_even(numbers):
    count=0
    for num in numbers:
        if num%2==0:
            count+=1
    return count
result=count_even(numbers)
print("Count even: ",result)