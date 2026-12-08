pos_num=0
neg_num=0
pos_sum=0
neg_sum=0
zero=0
for i in range(1,11):
    num=int(input(f"Enter the number {i}"))

    if num > 0:
        pos_num += 1
        pos_sum += num
    elif num < 0:
        neg_num += 1
        neg_sum += num
    else :
        zero += 1

    print(pos_num)
    print(pos_sum)
    print(neg_sum)
    print(neg_num)
    print(zero)