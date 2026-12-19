# Find the second larget element in n array

def second_largest(arr):
    large = 0
    second_large = 0
    for i in range(0,len(arr)):
        if arr[i]>large:
            second_large=large
            large=arr[i]
            
        elif arr[i]<large and arr[i]>second_large:
            second_large=arr[i]
    return second_large

arr=[12,35,10,14,16]
print(second_largest(arr))
