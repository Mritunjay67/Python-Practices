def divisor_sum(n):
    a=n
    b=1
    d=0
    while b<n:
        if n%b==0:
            d+=b
        b+=1
    return d
def classify_num(n):
    a=n
    b=1
    d=divisor_sum(n)

    if n<=0:
        return "Invalid Number"
    elif d>n:
        return "Abundant Number"
    elif d<n:
        return "Deficient Number"
    elif d==n:
        return "Perfect Number"
    else:
        None
result=classify_num(int(input("Enter the Number: ")))
print(result)