start=int(input("Enter starting number: "))
end=int(input("Enter ending number: "))
tot_prime=0
for i in range(start,end+1):
    count=0
    j=1
    while j<=i:
        if i%j==0:
            count+=1
        j+=1

    if count==2:
        print("Prime number",i)
        tot_prime+=1
    else:
        print(i)
print("Total prime numbers:", tot_prime)