numbers=list(map(int, input("Enter the lists: ").split()))
def most_frequency(numbers):
    l1=[]
    for num in numbers:
        if num in numbers:
            l1.append(num)
    return l1
result = most_frequency(numbers)
