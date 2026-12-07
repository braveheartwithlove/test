289. Game of Life
Medium

According to Wikipedia's article: "The Game of Life, also known simply as Life, is a cellular automaton devised by the British mathematician John Horton Conway in 1970."

The board is made up of an m x n grid of cells, where each cell has an initial state: live (represented by a 1) or dead (represented by a 0). Each cell interacts with its eight neighbors (horizontal, vertical, diagonal) using the following four rules (taken from the above Wikipedia article):

Any live cell with fewer than two live neighbors dies as if caused by under-population.
Any live cell with two or three live neighbors lives on to the next generation.
Any live cell with more than three live neighbors dies, as if by over-population.
Any dead cell with exactly three live neighbors becomes a live cell, as if by reproduction.
The next state of the board is determined by applying the above rules simultaneously to every cell in the current state of the m x n grid board. In this process, births and deaths occur simultaneously.

Given the current state of the board, update the board to reflect its next state.

Note that you do not need to return anything.

Example 1:

Input: board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
Output: [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]
Example 2:


Input: board = [[1,1],[1,0]]
Output: [[1,1],[1,1]]
 

Constraints:

m == board.length
n == board[i].length
1 <= m, n <= 25
board[i][j] is 0 or 1.
 

Follow up:

Could you solve it in-place? Remember that the board needs to be updated simultaneously: You cannot update some cells first and then use their updated values to update other cells.
In this question, we represent the board using a 2D array. In principle, the board is infinite, which would cause problems when the active area encroaches upon the border of the array (i.e., live cells reach the border). How would you address these problems?


Core Logic & Python Implementation

Instead of allocating an \(O(m \times n)\) copy of the grid, Greg's approach tracks both the current state and next state simultaneously inside each cell using temporary string markers (such as "1->0" or "0->1").
1. First Pass (Mark Transitions): Iterate through every cell and count its 8 neighbors. Check the cell's original state (by inspecting the first character of the cell) so in-place updates don't corrupt neighbor counts. Tag cells that change state with "1->0" (live to dead) or "0->1" (dead to live).
2. Second Pass (Finalize Board): Loop through the board again and strip out the old state and arrow, leaving only the new integer state (0 or 1).
python
from typing import List

class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        m, n = len(board), len(board[0])
        
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]
        
        # Pass 1: Encode transitions as strings ("old->new")
        for r in range(m):
            for c in range(n):
                live_neighbors = 0
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n:
                        # Check original state (1 or "1->0")
                        if board[nr][nc] == 1 or board[nr][nc] == "1->0":
                            live_neighbors += 1
                
                if board[r][c] == 1:
                    if live_neighbors < 2 or live_neighbors > 3:
                        board[r][c] = "1->0"
                else:
                    if live_neighbors == 3:
                        board[r][c] = "0->1"
                        
        # Pass 2: Decode back to final integers
        for r in range(m):
            for c in range(n):
                if board[r][c] == "1->0":
                    board[r][c] = 0
                elif board[r][c] == "0->1":
                    board[r][c] = 1