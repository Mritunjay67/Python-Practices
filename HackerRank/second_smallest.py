numbers=list(map(int, input("Enter the numbers: ").split()))
def second_smallest(numbers):
    small=None
    second_small=None
    for num in numbers:
        if small is None or num<small:
            if small is not None:
                second_small=small
            small=num
        elif num!=small and (second_small is None or num<second_small):
            second_small=num
    return second_small
result=second_smallest(numbers)
print(result)