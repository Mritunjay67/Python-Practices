numbers=list(map(int, input("enter the numbers: ").split()))
def find_min(numbers):
    minim=None
    for num in numbers:
        if minim is None:
            minim=num
        else:
            if num<minim:
                minim=num
    return minim
result=find_min(numbers)
print("Minimum Numbers: ",result)