def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the minimum element with element at index i
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# Example
arr = [64, 25, 12, 22, 11]
print("Sorted array:", selection_sort(arr))
