o solve LeetCode Snakes and Ladders (Problem 909) in Python—featured in Greg Hogg's Graph Questions playlist—use Breadth-First Search (BFS) to find the fewest dice rolls from square 1 to n^2.

Core Idea

• BFS for shortest moves: Each dice roll (1 to 6) is one step, so BFS reaches n^2 in the minimum number of turns.
• Boustrophedon board mapping: Squares start at the bottom-left (board[n - 1][0]) and alternate left/right each row going up. Converting a square number s (1-indexed) to (r, c) makes lookups clean.
• Single teleport per roll: If board[r][c] != -1, move to board[r][c] once—do not chain multiple snakes/ladders on the same roll.
• Visited set: Track visited squares so cycles (like snakes) don't cause infinite loops or redundant work.

Python Solution (BFS)

python
from collections import deque
from typing import List



class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        n = len(board)
        target = n * n -1

        # flattern the board into 1 D list with zigzag

        one_d_board =[]
        LEFT, RIGHT = 1, 2
        direction = RIGHT
        
        for i in range(n-1, -1, -1):
            row = board[i]
            if direction == RIGHT:
                one_d_board.extend(row)
                direction = LEFT
            else:
                one_d_board.extend(row[::-1])
                direction = RIGHT                
                
        
        q = deque()
        q.append((0,0))  # (square, rolls)
        visited = {0}

        while q:
            curr, rolls = q.popleft()
            if curr == target:
                return rolls

            for roll in range(1, 7):
                pos = curr + roll
                if pos <= target:
                    val = one_d_board[pos]
                    new_pos = pos if val ==-1 else val-1
                    
                    if new_pos not in visited:
                        visited.add (new_pos)
                        q.append((new_pos, rolls + 1))

        return -1
        
        
        
class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        n = len(board)
        target = n * n

        def get_coords(square: int):
            idx = square - 1
            row_from_bottom = idx // n
            row = n - 1 - row_from_bottom
            col_in_row = idx % n
            if row_from_bottom % 2 == 1:
                col = n - 1 - col_in_row
            else:
                col = col_in_row
            return row, col

        queue = deque([(1, 0)])  # (square, rolls)
        visited = {1}

        while queue:
            curr, rolls = queue.popleft()
            if curr == target:
                return rolls

            for dice in range(1, 7):
                nxt = curr + dice
                if nxt > target:
                    break

                r, c = get_coords(nxt)
                dest = board[r][c] if board[r][c] != -1 else nxt

                if dest not in visited:
                    visited.add(dest)
                    queue.append((dest, rolls + 1))

        return -1