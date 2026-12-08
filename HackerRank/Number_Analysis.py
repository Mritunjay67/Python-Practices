even=0
odd=0
maximum=None
minimum=None
total=0

for i in range(1,11):
    num=int(input(f"Enter any number {i}: "))

    if num%2==0:
        even += 1
    else :
        odd += 1

    total += num

    if maximum is None:
        maximum = num
        minimum = num
    else :
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num

avg = total/10
print("\n------Result-------")
print("even: ",even)
print("odd:", odd)
print("Maximum:", maximum)
print("Minimum:", minimum)
print("total: ", total)
print("average: ", avg)