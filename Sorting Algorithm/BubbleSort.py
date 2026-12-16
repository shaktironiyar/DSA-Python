def BubbleSort(list):
    n=len(list)
    for i in range(n-1):
        for j in range(n-i-1):
            if list[j]>list[j+1]:
                list[j],list[j+1]=list[j+1],list[j]
    return list

list=[23,90,12,56,43,89]

print(BubbleSort(list))

