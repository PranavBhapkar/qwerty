def binarySearch(arr,i,j,x):
    while i <= j:
        mid = i + (j - i) // 2
        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            return binarySearch(arr, mid+1, j, x)
        else:
            return binarySearch(arr, i, mid - 1, x)
        
    return -1 


arr = [1,2,3,4,5,6,7,8,9,11,12,24]
x = 11
i = 0
j = len(arr) - 1
result = binarySearch(arr, i, j, x)
print(result)
