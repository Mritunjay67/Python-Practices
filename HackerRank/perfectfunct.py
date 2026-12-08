def divisor_sum(n):
    a=n
    b=1
    d=0
    while b<n:
        if n%b==0:
            d+=b
        b+=1
    return d
def is_perfect(n):

    a=n
    b=1
    d=0
    if divisor_sum(n)==n:
        return True
    else:
        return False

result=is_perfect(int(input("enter the number: ")))
print("is perfect: ",result)