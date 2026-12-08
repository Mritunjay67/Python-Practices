numbers=list(map(int, input("Enter the numbers: ").split()))
def second_largest(numbers):
    larg=None
    second_larg=None
    third_larg=None
    for num in numbers:
        if larg is None or num>larg:
            third_larg=second_larg
            second_larg=larg
            larg=num
        elif num!=larg and (second_larg is None or num>second_larg):
            third_larg=second_larg
            second_larg=num
        elif second_larg!=num and (third_larg is None or num>third_larg):
            third_larg=num

    return third_larg, second_larg

result=second_largest(numbers)
print(result)