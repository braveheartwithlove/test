To find the single non-repeating element in an array, the optimal approach depends on the exact constraints of your problem.

1. Standard Case: Every other element appears twice (Optimal)

If every element appears exactly twice except for one (like LeetCode 136: Single Number), use Bitwise XOR (^).
• How it works. XORing a number with itself cancels out to 0 (\(a \oplus a = 0\)), and XORing with 0 returns the number (\(a \oplus 0 = a\)). Because XOR is commutative and associative, all duplicate pairs cancel out, leaving only the unique number.
• Complexity. \(O(n)\) time and \(O(1)\) extra space.
python
def find_single_xor(nums):
    result = 0
    for num in nums:
        result ^= num
    return result

# Example: [4, 1, 2, 1, 2] -> 4
Use code with caution.

2. General Case: Duplicates can appear any number of times

If duplicates can appear more than twice (e.g., 3 or 4 times) or if there are multiple unique elements and you need the first one, use a Hash Map (Frequency Counter).
• How it works. Count the occurrences of each element in a dictionary, then loop through the array again to return the element with a count of 1.
• Complexity. \(O(n)\) time and \(O(n)\) extra space.
python
from collections import Counter

def find_single_hashmap(nums):
    counts = Counter(nums)
    for num in nums:
        if counts[num] == 1:
            return num
    return None

# Example: [2, 2, 2, 5, 3, 3] -> 5
Use code with caution.

3. Sorted Array Case: Every other element appears twice

If the array is already sorted (like LeetCode 540: Single Element in a Sorted Array), use Binary Search.
• How it works. Before the single element, pairs start at even indices (0, 2, 4...). After the single element, pairs shift to start at odd indices (1, 3, 5...). You can bisect the array based on this parity shift.
• Complexity. \(O(\log n)\) time and \(O(1)\) extra space.
python
def find_single_sorted(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if mid % 2 == 1:
            mid -= 1  # Ensure mid is at an even index
        if nums[mid] == nums[mid + 1]:
            left = mid + 2
        else:
            right = mid
    return nums[left]

# Example: [1, 1, 2, 3, 3, 4, 4] -> 2
Use code with caution.

Summary Comparison


Scenario	Best Approach	Time Complexity	Space Complexity
Unsorted, pairs only	Bitwise XOR	\(O(n)\)	\(O(1)\)
Unsorted, any repeat count	Hash Map	\(O(n)\)	\(O(n)\)
Sorted, pairs only	Binary Search	\(O(\log n)\)	\(O(1)\)

If you'd like code in a different language or have specific problem constraints—such as elements repeating three times (Single Number II) or two unique elements (Single Number III)—let me know and I can tailor the solution.