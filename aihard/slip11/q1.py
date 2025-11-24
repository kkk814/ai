def selection_sort(arr):
    """
    Sorts an array of integers in ascending order using the Selection Sort algorithm.
    
    :param arr: A list of integers to be sorted.
    """
    # Get the total number of elements in the array
    n = len(arr)
    
    # Traverse through all array elements
    # The outer loop moves the boundary of the unsorted subarray
    for i in range(n):
        
        # --- Find the minimum element in the unsorted part of the array ---
        # Assume the first element of the unsorted part is the minimum
        min_index = i
        
        # The inner loop iterates through the unsorted part to find the actual minimum
        for j in range(i + 1, n):
            # If we find an element smaller than our current minimum
            if arr[j] < arr[min_index]:
                # Update the index of the minimum element
                min_index = j
                
        # --- Swap the found minimum element with the first element of the unsorted part ---
        # This moves the smallest element to its correct sorted position
        arr[i], arr[min_index] = arr[min_index], arr[i]
        
        # Print the state of the array after each pass (optional, for visualization)
        print(f"Pass {i+1}: {arr}")

# --- Main Program ---

# 1. Define an unsorted array of integers
my_array = [64, 25, 12, 22, 11]

# 2. Print the original array
print("Original array:")
print(my_array)
print("\nStarting Selection Sort...")

# 3. Call the sorting function
selection_sort(my_array)

# 4. Print the final sorted array
print("\nSorted array in ascending order:")
print(my_array)
