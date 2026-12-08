list1=[10,20,30,40,50]
list2=[20,40,60,80]

def common_elements(list1,list2):
    common_list=[]
    for lists1 in list1:
        if lists1 in list2:
            common_list.append(lists1)
    return common_list

result=common_elements(list1,list2)
print(result)