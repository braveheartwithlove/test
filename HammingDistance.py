477. Total Hamming Distance

The Hamming distance between two integers is the number of positions at which the corresponding bits are different.

Given an integer array nums, return the sum of Hamming distances between all the pairs of the integers in nums.

Example 1:

Input: nums = [4,14,2]
Output: 6
Explanation: In binary representation, the 4 is 0100, 14 is 1110, and 2 is 0010 (just
showing the four bits relevant in this case).
The answer will be:
HammingDistance(4, 14) + HammingDistance(4, 2) + HammingDistance(14, 2) = 2 + 2 + 2 = 6.
Example 2:

Input: nums = [4,14,4]
Output: 4

from typing import List


def totalHammingDistance(nums: List[int]) -> int:
  total_distance = 0
  n = len(nums)

  # Check each bit position from 0 to 31 (standard 32-bit integers)
  for bit in range(32):
    ones = 0
    for num in nums:
      # Check if the current bit is set to 1
      ones += (num >> bit) & 1

    zeros = n - ones
    # Every '1' paired with every '0' contributes 1 to the Hamming distance
    total_distance += ones * zeros

  return total_distance


# Example usage:
nums = [4, 14, 2]
print(totalHammingDistance(nums))  # Output: 6
• Bit-by-bit independence. Each bit position contributes independently to the total Hamming distance.
• Pair counting. If k numbers have a 1 at bit position i, then n - k numbers have a 0 at that position. Pairing every 1 with every 0 yields k × (n - k) differing pairs for that specific bit.
• Complexity. The outer loop runs a fixed 32 times (or 30 times if constrained to 10⁹), giving \(O(32 \cdot N) = O(N)\) time complexity and O(1) auxiliary space. You can explore a full breakdown of this approach in the AlgoMonster Total Hamming Distance Guide.
