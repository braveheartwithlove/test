The recursive divide-and-conquer approach for Construct Quad Tree (LeetCode 427) in Python checks if a grid region has uniform values, returning a leaf node if so or splitting it into four quadrants otherwise. You can watch Greg Hogg walk through this exact solution in Construct Quad Tree - LeetCode 427 - Trees (Python).

How the Divide-and-Conquer Logic Works

• Base Case (Uniform Region): Check if every cell in the current sub-grid has the same value (0 or 1). If so, return a leaf node (isLeaf = True, val = grid[r][c]) with no children.
• Recursive Step (Mixed Values): If the region contains both 0s and 1s, split it down the middle using integer division:
	• mid_row = (row_top + row_bottom) // 2
	• mid_col = (col_left + col_right) // 2
• Four Quadrants: Recursively build topLeft, topRight, bottomLeft, and bottomRight nodes, then combine them into a non-leaf node (isLeaf = False).

Python Implementation

python
class Node:
    def __init__(self, val, isLeaf, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight


def construct(grid: list[list[int]]) -> Node:
    def dfs(r0: int, r1: int, c0: int, c1: int) -> Node:
        first = grid[r0][c0]
        if all(grid[r][c] == first for r in range(r0, r1) for c in range(c0, c1)):
            return Node(val=bool(first), isLeaf=True)

        mid_r = (r0 + r1) // 2
        mid_c = (c0 + c1) // 2

        return Node(
            val=True,
            isLeaf=False,
            topLeft=dfs(r0, mid_r, c0, mid_c),
            topRight=dfs(r0, mid_r, mid_c, c1),
            bottomLeft=dfs(mid_r, r1, c0, mid_c),
            bottomRight=dfs(mid_r, r1, mid_c, c1),
        )

    return dfs(0, len(grid), 0, len(grid))