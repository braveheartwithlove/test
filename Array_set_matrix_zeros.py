73. Set Matrix Zeroes
Medium

Given an m x n integer matrix matrix, if an element is 0, set its entire row and column to 0's.

You must do it in place.

Example 1:

Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]
Example 2:

Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
Time: O(M*N), O(1)

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        m, n = len(matrix), len(matrix[0])
        zero_rows, zeros_cols = set(), set()
        
        for i in range(m):
            for j in range(n):
                if matrix[i][j] ==0:
                    zero_rows.add(i)
                    zero_cols.add(j)
                    
        for i in range(m):
            for j in range(n):
                if i in zero_rows or j in zero_cols:
                    matrix[i][j]=0
                    
matrix = [[0,1,0],[1,1,1],[1,1,1]]
zero_rows =(0)
zeros_cols =(0,2)

Bruth force
Time: O(M*N*(M+N)), O(1)
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        m, n = len(matrix), len(matrix[0])
        
        def zero_row(i):
            for j in range(n):
                if matrix[i][j] != 0:
                    matrix[i][j] = '*':
        def zero_col(j):
            for j in range(m):
                if matrix[i][j] != 0:
                    matrix[i][j] = '*':
        
        for i in range(m):
            for j in range(n):
                if matrix[i][j] ==0:
                    zero_row(i)
                    zero_col(j)
                    
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == '*':
                    matrix[i][j]=0