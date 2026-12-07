617. Merge Two Binary Trees
Easy

You are given two binary trees root1 and root2.

Imagine that when you put one of them to cover the other, some nodes of the two trees are overlapped while the others are not. You need to merge the two trees into a new binary tree. The merge rule is that if two nodes overlap, then sum node values up as the new value of the merged node. Otherwise, the NOT null node will be used as the node of the new tree.

Return the merged tree.

Note: The merging process must start from the root nodes of both trees.

Example 1:


Input: root1 = [1,3,2,5], root2 = [2,1,3,null,4,null,7]
Output: [3,4,5,5,4,null,7]
Example 2:

Input: root1 = [1], root2 = [1,2]
Output: [2,2]
 
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import Optional
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def mergeTrees(
        self, root1: Optional[TreeNode], root2: Optional[TreeNode]
    ) -> Optional[TreeNode]:
        """
        Merge two binary trees by summing overlapping nodes.
      
        Args:
            root1: Root of the first binary tree
            root2: Root of the second binary tree
          
        Returns:
            Root of the merged binary tree
        """
        # Base case: if one tree is empty, return the other tree
        if root1 is None:
            return root2
        if root2 is None:
            return root1
      
        # Create a new node with the sum of both nodes' values
        merged_node = TreeNode(root1.val + root2.val)
      
        # Recursively merge the left subtrees
        merged_node.left = self.mergeTrees(root1.left, root2.left)
      
        # Recursively merge the right subtrees
        merged_node.right = self.mergeTrees(root1.right, root2.right)
      
        return merged_node


# this function builds a tree from input; you don't have to modify it
# learn more about how trees are encoded in https://algo.monster/problems/serializing_tree
def build_tree(nodes, f):
    val = next(nodes)
    if val == "x":
        return None
    left = build_tree(nodes, f)
    right = build_tree(nodes, f)
    return Node(f(val), left, right)

def format_tree(node):
    if node is None:
        yield "x"
        return
    yield str(node.val)
    yield from format_tree(node.left)
    yield from format_tree(node.right)

if __name__ == "__main__":
    root1 = build_tree(iter(input().split()), int)
    root2 = build_tree(iter(input().split()), int)
    res = merge_two_binary_trees(root1, root2)
    print(" ".join(format_tree(res)))
