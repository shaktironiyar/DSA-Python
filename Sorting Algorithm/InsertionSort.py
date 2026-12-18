def InsertionSort(data):
    n=len(data)
    for i in range(1,n):
        key=data[i]
        j=i-1
        
        while (j>=0 and key<data[j]):
            data[j+1]=data[j]
            j=j-1
        
        data[j+1]=key
    return data

data=[45,23,56,78,8,54]
print(InsertionSort(data))

