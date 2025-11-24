def selection_sort_desc(arr):
    n = len(arr)

    for i in range(n):
        max_index = i
        for j in range(i + 1, n):
            if arr[j] > arr[max_index]:
                max_index = j

        # Swap the found maximum with arr[i]
        arr[i], arr[max_index] = arr[max_index], arr[i]

    return arr


# Example
arr = [64, 25, 12, 22, 11]
print("Sorted (Descending):", selection_sort_desc(arr))
