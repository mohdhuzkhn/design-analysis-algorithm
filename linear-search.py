def linear_search(arr):
    max_num = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > max_num:
            max_num = arr[i]
    return max_num                  

arr = [22,4,55,66,77,6,7,46,10]
print("Maximum number is:", linear_search(arr))