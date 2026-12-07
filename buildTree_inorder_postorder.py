Construct Binary Tree from Inorder and Postorder Traversal
106. Construct Binary Tree from Inorder and Postorder Traversal

Given two integer arrays inorder and postorder where inorder is the inorder traversal of a binary tree and postorder is the postorder traversal of the same tree, construct and return the binary tree.

Example 1:
Input: inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]
Output: [3,9,20,null,null,15,7]
Example 2:
Input: inorder = [-1], postorder = [-1]
Output: [-1]

def buildTree(inorder, postorder):
    if not inorder or not postorder:
        return None
    inorder_map ={val:idx for idx, val in enumerate(inorder)}
    
    def build(left,right):
        if left>right: return None
        
        root_val =postorder.pop()
        root = TreeNode(root_val)
        
        mid = inorder_map[root_val]
        
        root.right  = build(mid+1, right)
        root.left = build(left, mid-1)
        
        return root
        
    
    return build(0,len(inorder)-1)
		
		
 
    # The last element in postorder is the root
    root_val = postorder.pop()
    root = TreeNode(root_val)
 
    # Find the index of the root in inorder
    inorder_index = inorder.index(root_val)
 
    # Build right and left subtrees
    root.right = buildTree(inorder[inorder_index + 1:], postorder)
    root.left = buildTree(inorder[:inorder_index], postorder)
 
    return root
	
	
	
To construct a binary tree from inorder and postorder traversal arrays in Python, the following code can be used. This implementation utilizes recursion to build the tree based on the properties of the traversals.

class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
 
def buildTree(inorder, postorder):
    if not inorder or not postorder:
        return None
 
    # The last element in postorder is the root
    root_val = postorder.pop()
    root = TreeNode(root_val)
 
    # Find the index of the root in inorder
    inorder_index = inorder.index(root_val)
 
    # Build right and left subtrees
    root.right = buildTree(inorder[inorder_index + 1:], postorder)
    root.left = buildTree(inorder[:inorder_index], postorder)
 
    return root
 
# Example usage:
inorder = [9, 3, 15, 20, 7]
postorder = [9, 15, 7, 20, 3]
root = buildTree(inorder, postorder)
 
This code defines a TreeNode class for the nodes of the tree and a buildTree function that constructs the binary tree. The function works by:

Taking the last element of the postorder array as the root.
Finding the index of this root in the inorder array to determine the left and right subtrees.
Recursively building the right and left subtrees using the corresponding segments of the inorder and postorder arrays.