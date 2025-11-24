def selection_sort_descending(arr):
    """
    Sorts an array of integers in descending order using the Selection Sort algorithm.
    
    :param arr: A list of integers to be sorted.
    """
    # Get the total number of elements in the array
    n = len(arr)
    
    # Traverse through all array elements
    # The outer loop moves the boundary of the unsorted subarray
    for i in range(n):
        
        # --- Find the maximum element in the unsorted part of the array ---
        # Assume the first element of the unsorted part is the maximum
        max_index = i
        
        # The inner loop iterates through the unsorted part to find the actual maximum
        for j in range(i + 1, n):
            # --- KEY CHANGE FOR DESCENDING ORDER ---
            # Use '>' to find the largest element instead of the smallest
            if arr[j] > arr[max_index]:
                max_index = j
                
        # --- Swap the found maximum element with the first element of the unsorted part ---
        # This moves the largest element to its correct sorted position
        arr[i], arr[max_index] = arr[max_index], arr[i]
        
        # Optional: Print the state of the array after each pass for visualization
        print(f"Pass {i+1}: {arr}")

# --- Main Program ---

# 1. Define an unsorted array of integers
my_array = [64, 25, 12, 22, 11]

# 2. Print the original array
print("Original array:")
print(my_array)
print("\nStarting Selection Sort (Descending)...")

# 3. Call the sorting function
selection_sort_descending(my_array)

# 4. Print the final sorted array
print("\nSorted array in descending order:")
print(my_array)