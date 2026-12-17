def SelectionSort(data):
    length=len(data)
    for i in range(length-1):
        small_data=data[i]
        pos=i
        for j in range(i+1,length):
            if (data[j] < small_data):
                small_data=data[j]
                pos=j
        if (i!=pos):
            data[i],data[pos]=data[pos],data[i]
    return data
        
 


data=[45,23,56,78,8,54]
print(SelectionSort(data))