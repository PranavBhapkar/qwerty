arr = [3, 6, 9, 12, 15, 21, 28, 35, 42, 56, 70, 84, 100, float('inf'), float('inf'), float('inf'), ...]

def find_first_infinity(arr):
    start = 0
    end = 1
    while arr[end] != float('inf'):
        start = end
        end *= 2

    while start <= end:
        mid = start + (end - start) // 2

        if arr[mid] == float('inf'):
            if arr[mid-1] != float('inf'):
                return mid        
        elif arr[mid] != float('inf'):
            start = mid + 1

    
    return -1
   

a = find_first_infinity(arr)
print(a)
