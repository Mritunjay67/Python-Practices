numbers=list(map(int,input("Enter the numbers: ").split()))
unique=[]
def remove_duplicates(numbers):
    unique=[]
    for num in numbers:
        if num not in unique:
            unique.append(num)
    return unique
result=remove_duplicates(numbers)
print(result)
            
        