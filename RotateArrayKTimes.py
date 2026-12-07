from ast import List


def rotate_array(self, nums: List[int], k: int) -> None:
    """
    Do not return anything, modify nums in-place instead.
    :param self:
    :param nums:
    :param k:
    :return:
    """
    n = len(nums)
    k = k % n
    ret_lst = []
    for i in range(n-k, n):
        ret_lst.append(nums[i])
    for i in range(n-k):
        ret_lst.append(nums[i])
    for i in range(n):
        nums[i] = ret_lst[i]


def rotate_array(self, nums: List[int], k: int) -> None:
    """
    Do not return anything, modify nums in-place instead.
    :param self:
    :param nums:
    :param k:
    :return:
    """
    n = len(nums)
    k = k % n
    def reverse(arr, start, end):
        l, r = start, end
        while l < r:
            arr[l], arr[r] = arr[r], arr[l]
            l, r = l + 1, r - 1

    #1 revsere the whole thing
    reverse(nums, 0, n - 1)
    # 2 revsere the  frist parntitio
    reverse(nums, 0, k-1)
    # 32 revsere the  2nd parntitio
    reverse(nums, k, n - 1)


To rotate an array in Python by k positions, several methods can be used. The most common approaches include slicing, using a deque, or in-place reversal. Here’s a brief overview of each method:

1. Slicing Method
This is a simple and efficient way to rotate an array:

def rotate_array(arr, k):
    k = k % len(arr)  # Handle cases where k > len(arr)
    return arr[-k:] + arr[:-k]

2. Using Deque
The collections.deque allows for efficient appends and pops from both ends:

from collections import deque

def rotate_array(arr, k):
    d = deque(arr)
    d.rotate(k)
    return list(d)

3. In-Place Reversal
This method reverses parts of the array to achieve the rotation:

def rotate_array(arr, k):
    k = k % len(arr)
    arr.reverse()  # Reverse the entire array
    arr[:k] = reversed(arr[:k])  # Reverse the first k elements
    arr[k:] = reversed(arr[k:])  # Reverse the rest

Complexity Analysis

Slicing: O(n) time and space complexity.
Deque: O(n) time complexity, O(n) space complexity.
In-Place Reversal: O(n) time complexity and O(1) space complexity.
189. Rotate Array
Medium
Given an integer array nums, rotate the array to the right by k steps, where k is non-negative.
Example 1:

Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]
Explanation:
rotate 1 steps to the right: [7,1,2,3,4,5,6]
rotate 2 steps to the right: [6,7,1,2,3,4,5]
rotate 3 steps to the right: [5,6,7,1,2,3,4]
Example 2:

Input: nums = [-1,-100,3,99], k = 2
Output: [3,99,-1,-100]
Explanation:
rotate 1 steps to the right: [99,-1,-100,3]
rotate 2 steps to the right: [3,99,-1,-100]