Maximum Product of Two Elements in an Array 
Given the array of integers nums, you will choose two different indices i and j of that array. Return the maximum value of (nums[i]-1)*(nums[j]-1).
Example 1:

Input: nums = [3,4,5,2]
Output: 12 
Explanation: If you choose the indices i=1 and j=2 (indexed from 0), you will get the maximum value, that is, (nums[1]-1)*(nums[2]-1) = (4-1)*(5-1) = 3*4 = 12. 
Example 2:

Input: nums = [1,5,4,5]
Output: 16
Explanation: Choosing the indices i=1 and j=3 (indexed from 0), you will get the maximum value of (5-1)*(5-1) = 16.
Example 3:

Input: nums = [3,7]
Output: 12
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max1 = 0
        max2 = 0
        
        for num in nums:
            if num > max1:
                max2 = max1
                max1 = num
            elif num > max2:
                max2 = num
                
        return (max1 - 1) * (max2 - 1)


Variation: General Array (Including Negative Numbers)

If you are solving the general array variation (not LeetCode 1464) where you just need nums[i] * nums[j] and the array can contain negative numbers, two negative numbers can multiply to a larger positive product:
python
def max_product_general(nums: list[int]) -> int:
    max1 = max2 = float('-inf')
    min1 = min2 = float('inf')
    
    for num in nums:
        if num > max1:
            max2, max1 = max1, num
        elif num > max2:
            max2 = num
            
        if num < min1:
            min2, min1 = min1, num
        elif num < min2:
            min2 = num
            
    return max(max1 * max2, min1 * min2)
    
    