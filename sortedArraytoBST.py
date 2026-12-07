To convert a sorted array into a height-balanced binary search tree (BST) in Python, recursively pick the middle element of the array as the root, then build the left and right subtrees from the left and right halves using index pointers.

Optimal Python Implementation (O(n) Time, \(O(\log n)\) Space)

Using index pointers (left and right) avoids slicing the list at every step, keeping space complexity down to the recursion stack height.
python
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def build_tree(left: int, right: int) -> Optional[TreeNode]:
            # Base case: no elements left in this subarray
            if left > right:
                return None
            
            # Pick the middle element to keep the tree balanced
            mid = (left + right) // 2
            node = TreeNode(nums[mid])
            
            # Recursively build left and right subtrees
            node.left = build_tree(left, mid - 1)
            node.right = build_tree(mid + 1, right)
            
            return node
            
        return build_tree(0, len(nums) - 1)