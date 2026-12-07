Create Target Array in the Given Order #15 Most Asked
Easy
Given two arrays of integers nums and index. Your task is to create target array under the following rules:

Initially target array is empty.
From left to right read nums[i] and index[i], insert at index index[i] the value nums[i] in target array.
Repeat the previous step until there are no elements to read in nums and index.
Return the target array.

It is guaranteed that the insertion operations will be valid.

Example 1:

Input: nums = [0,1,2,3,4], index = [0,1,2,2,1]
Output: [0,4,1,3,2]
Explanation:
nums       index     target
0            0        [0]
1            1        [0,1]
2            2        [0,1,2]
3            2        [0,1,3,2]
4            1        [0,4,1,3,2]
Example 2:

Input: nums = [1,2,3,4,0], index = [0,1,2,3,0]
Output: [0,1,2,3,4]
Explanation:
nums       index     target
1            0        [1]
2            1        [1,2]
3            2        [1,2,3]
4            3        [1,2,3,4]
0            0        [0,1,2,3,4]
Example 3:

Input: nums = [1], index = [0]
Output: [1]

from typing import List

class Solution:
    def createTargetArray(self, nums: List[int], index: List[int]) -> List[int]:
        target = []
        for num, idx in zip(nums, index):
            target.insert(idx, num)
        return target

• Pairing elements. zip(nums, index) iterates through both lists simultaneously, pairing each value num with its destination position idx.
• Inserting and shifting. target.insert(idx, num) places num at position idx and automatically shifts existing elements at or after idx one spot to the right.
• Complexity. Time complexity is \(O(n^2)\) because list.insert() shifts elements in \(O(n)\) time inside an \(O(n)\) loop. Space complexity is \(O(n)\) to store the output array (or \(O(1)\) auxiliary space).
