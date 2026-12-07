105. Construct Binary Tree from Preorder and Inorder Traversal

Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree.

Example 1:
Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]
Example 2:
Input: preorder = [-1], inorder = [-1]
Output: [-1]

def buildTree(preorder, inorder):
    if not inorder or not postorder:
        return None
    inorder_map ={val:idx for idx, val in enumerate(inorder)}
    preorder_idx =[0]
    
    def build(left,right):
        if left>right: return None
        
        root_val =preorder[preorder_idx[0]]
        preorder_idx[0] +=1
        root = TreeNode(root_val)
        
        root.left  = build(left, inorder_map[root_val]-1)
        root.right = build(inorder_map[root_val]+1, right)
        
        return root
        
    
    return build(0,len(preorder)-1)
		
		
 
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