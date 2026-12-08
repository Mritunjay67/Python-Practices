numbers=list(map(int, input("Enter the Numbers: ").split()))
def analyze_numbers(numbers):
    count1=0
    d1=0
    count2=0
    d2=0
    count3=0
    
    for num in numbers:
        if num>0:
            count1+=1
            d1+=num
        elif num<0:
            count2+=1
            d2+=num
        else:
            count3+=1
    return count1,count2,count3,d1,d2
result1=analyze_numbers(numbers)
print(result1)