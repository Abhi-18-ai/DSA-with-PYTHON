# Find the all occurance of an element

def occurnce(arr,target):
    total = 0
    index = []
    for i in range(0,len(arr)):
        if arr[i]==target:
            index.append(i)
            total+=1
            
    return total, index

    

arr=[1,2,1,5,6,8,1,6,3]
print(occurnce(arr,1))

