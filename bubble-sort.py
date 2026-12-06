print ("Bubble Sort Algorithm")
arr = [22,4,55,66,77,6,7,46,10]

def bubble_sort(arr):
    for i in range (len(arr)):
        for j in range (i+1 ,len(arr)):
            if (arr[j]<arr[i]):
                arr[i],arr[j] = arr[j],arr[i]
    return arr

print("Original array:", arr)
sorted_arr = bubble_sort(arr)
print("Sorted array:", sorted_arr)
