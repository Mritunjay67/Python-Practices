def divisor_sum(n):
    a=1
    d=0

    while a<n:
        if n%a==0:
            d+=a
        a+=1

    return d

def is_abudant(n):
    a=1
    d=0

    if n<=0:
        return False
    else:
        d=divisor_sum(n)
        
        if d>n:
            return True
        else:
            return False
        

result=is_abudant(int(input("Enter the Number: ")))
print("Is Abudant: ",result)