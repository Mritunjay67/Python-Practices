n=25
temp=n
Square=n**2
count=0
print(Square)
while temp>0:
    temp=temp//10
    count+=1

last_digit=Square%(10**count)

if n==last_digit:
    print("Automorphic")
else:
    print("Not")