Bubble sort is a simple sorting algorithm that repeatedly steps through a list, compares adjacent elements, and swaps them if they are in the wrong order. This process is repeated until the list is sorted. Here’s a basic implementation in Python:

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        # Track if a swap was made
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]  # Swap
                swapped = True
        # If no swaps were made, the array is sorted
        if not swapped:
            break
    return arr

def bubble_sort(arr):
    n = len(arr)

    flag = True
    while flag:
        flag = False
        for i in range(1,n):
            if arr[i-1] > arr[i]:
                flag = True
                arr[i-1], arr[i] = arr[i], arr[i-1]


    for i in range(n):
        # Track if a swap was made
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]  # Swap
                swapped = True
        # If no swaps were made, the array is sorted
        if not swapped:
            break
    return arr


# Example usage:
arr = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(arr))  # Output: [11, 12, 22, 25, 34, 64, 90]

Key Features
Time Complexity: Average and worst-case is
O
(
n
2
)
O(n
​2
​​
), where
n
n is the number of items being sorted.
Space Complexity:
O
(
1
)
O(1), as it is an in-place sorting algorithm.
Stability: Bubble sort is a stable sort, meaning that it maintains the relative order of records with equal keys