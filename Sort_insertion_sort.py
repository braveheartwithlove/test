Insertion sort is a simple sorting algorithm that builds a sorted array one element at a time. It works by iterating through the list, comparing each element with those in the sorted portion, and inserting it into the correct position.

How Insertion Sort Works
Initialization: Start with the second element (index 1) as the key.
Comparison: Compare the key with elements in the sorted portion (to its left).
Shifting: Shift larger elements one position to the right to make space for the key.
Insertion: Insert the key into its correct position.
Repeat: Continue this process for all elements in the list.
Python Implementation
Here’s a simple implementation of insertion sort in Python:

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Example usage
arr = [12, 11, 13, 5, 6]
print(insertion_sort(arr))  # Output: [5, 6, 11, 12, 13]

Complexity
Time Complexity: O(n²) in the worst case, O(n) in the best case (when the array is already sorted).
Space Complexity: O(1) since it is an in-place sorting algorithm.

def insertion_sort(arr):

    n =len(arr)
    # Start from the second element (index 1)
    for i in range(n):
        for j in range(i, 0 -1):
            if arr[j - 1] > arr[j]:
                arr[j], arr[j - 1] = arr[j - 1], arr[j]
            else:   # Move elements greater than key one position ahead
                break
