199. Binary Tree Right Side View

Given the root of a binary tree, imagine yourself standing on the right side of it, return the values of the nodes you can see ordered from top to bottom.

Example 1:

Input: root = [1,2,3,null,5,null,4]

Output: [1,3,4]


Example 2:

Input: root = [1,2,3,4,null,null,null,5]

Output: [1,3,4,5]

Explanation:


Example 3:

Input: root = [1,null,3]

Output: [1,3]

Example 4:

Input: root = []

Output: []

class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
    
        curr=[]
        queue=deque()
        queue.append(root)
        while queue:
            n=len(queue)
            for i in range(n):
                node=queue.popleft()
                if i == n-1:
                    curr.append(node.val)
                if node.left: queue.append(node.left)
                if node.right: queue.append(node.right)

        return curr

using bfs you can solve it in less complicated way , as you just return the last value in queue