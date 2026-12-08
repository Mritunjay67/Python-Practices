numbers=list(map(int, input("Enter the numbers: ").split()))
def find_max(numbers):
    maxim=None
    for num in numbers:
        if maxim is None:
            maxim=num
        else:
            if num>maxim:
                maxim=num
    return maxim
result=find_max(numbers)
print("Result max= ",result)
