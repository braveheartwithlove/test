130. Surrounded Regions
You are given an m x n matrix board containing letters 'X' and 'O', capture regions that are surrounded:

Connect: A cell is connected to adjacent cells horizontally or vertically.
Region: To form a region connect every 'O' cell.
Surround: A region is surrounded if none of the 'O' cells in that region are on the edge of the board. Such regions are completely enclosed by 'X' cells.
To capture a surrounded region, replace all 'O's with 'X's in-place within the original board. You do not need to return anything.

Example 1:

Input: board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]

Output: [["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]

Explanation:


In the above diagram, the bottom region is not captured because it is on the edge of the board and cannot be surrounded.

Example 2:

Input: board = [["X"]]

Output: [["X"]]

 
 Greg Hogg solves LeetCode 130 (Surrounded Regions) in Python using a boundary-first Depth-First Search (DFS) approach that marks edge-connected 'O' cells as 'S' (saved) before flipping remaining 'O' cells to 'X'.

How the Approach Works

1. Seed from the border: Find every 'O' on the top, bottom, left, and right edges of the grid and push its coordinates onto a stack.
2. Mark safe regions: Pop coordinates from the stack, mark each 'O' as 'S' (saved), and push adjacent 'O' neighbors (up, down, left, right) within bounds.
3. Flip the board: Loop through every cell—turn 'S' back into 'O', and turn any leftover 'O' (completely surrounded) into 'X'.

Python Implementation (Iterative DFS)

def solve(board: list[list[str]]) -> None:
    if not board or not board[0]:
        return

    m, n = len(board), len(board[0])
    stk = []
    
    #load edge O's onto stack
    
    #first and last row
    for j in range(col):
        if board[0][j] == 'O': stk.append((0,j)) #first row
        if m>1 and board[m-1][j] =='O': stk.append((m-1,j)) #last row (if more than 1 row)
    
    #first and last col (avoid double-counting)
    for i in range(1, m-1):
        if board[i][0] == 'O': stk.append((i,0)) #first col
        if n>1 and board[i][n-1] =='O': stk.append((i,n-1)) #last col (if more than 1 col)
                

    while stk:
        i, j = stk.pop()
        board[i][j] = "S"
        for i_off, j_off in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            r, c = i + i_off, j + j_off
            if 0 <= r < m and 0 <= c < n and board[r][c] == "O":
                stk.append((r, c))

    for i in range(m):
        for j in range(n):
            if board[i][j] == "S":
                board[i][j] = "O"
            elif board[i][j] == "O":
                board[i][j] = "X"
                
                
def solve(board: list[list[str]]) -> None:
    if not board or not board[0]:
        return

    rows, cols = len(board), len(board[0])
    stack = []

    for r in range(rows):
        for c in range(cols):
            if r in (0, rows - 1) or c in (0, cols - 1):
                if board[r][c] == "O":
                    stack.append((r, c))

    while stack:
        r, c = stack.pop()
        if board[r][c] != "O":
            continue
        board[r][c] = "S"
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                stack.append((nr, nc))

    for r in range(rows):
        for c in range(cols):
            if board[r][c] == "S":
                board[r][c] = "O"
            elif board[r][c] == "O":
                board[r][c] = "X"