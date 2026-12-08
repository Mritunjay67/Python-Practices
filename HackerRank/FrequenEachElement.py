lists1=list(map(int,input("Enter the lists ").split()))
def frequency_count(lists1):
    freq={}
    for num in lists1:
        if num in freq:
            freq[num]+=1
        else: freq[num]=1
    return freq
result=frequency_count(lists1)
print(result)