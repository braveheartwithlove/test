class Solution:
    def mintrianglepath(self, triangle: List[List[int]]) -> int:
        def min_path(i,j):
            if i==0:
                return triangle[0][0]
            if j==0:
                return triangle[i][j] +min_path(i-1,j) # first element,
            if j == len(triangle[i])-1:
                return triangle[i][j] +min_path(i-1,j-1) # last element,

            above_left = triangle[i][j] + min_path(i-1,j-1)  # left
            above_right = triangle[i][j] + min_path(i-1,j)  #right

            return min(above_left, above_right)

        m =len(triangle)
        n =len(triangle[m-1]) #last row
        return min(min_path(m-1,j) for j in range(n))

Time: O(n*2^m)

#Memoization
class Solution:
    def mintrianglepath(self, triangle: List[List[int]]) -> int:
        memo = {(0,0):triangle[0][0]}
        def min_path(i,j):
            if (i,j) not in memo:
                if i==0:
                    return triangle[0][0]
                if j==0:
                    return triangle[i][j] +min_path(i-1,j) # first element,
                if j == len(triangle[i])-1:
                    return triangle[i][j] +min_path(i-1,j-1) # last element,

                above_left = triangle[i][j] + min_path(i-1,j-1)  # left
                above_right = triangle[i][j] + min_path(i-1,j)  #right
                memo[(i, j)] = min(above_left, above_right)


            return memo[(i, j)]

        m =len(triangle)
        n =len(triangle[m-1]) #last row
        return min(min_path(m-1,j) for j in range(n))

Time: O(n*m)


class Solution:
    def mintrianglepath(self, triangle: List[List[int]]) -> int:
        for row in range(len(triangle)-2, -1, -1):
            for col in range(len(triangle[row])):
                triangle[row][col] += min(triangle[row+1][col], triangle[row+1][col+1])

        return triangle[0][0]


120. Triangle
Medium
Given a triangle array, return the minimum path sum from top to bottom.

For each step, you may move to an adjacent number of the row below. More formally, if you are on index i on the current row, you may move to either index i or index i + 1 on the next row.



Example 1:

Input: triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
Output: 11
Explanation: The triangle looks like:
   2
  3 4
 6 5 7
4 1 8 3
The minimum path sum from top to bottom is 2 + 3 + 5 + 1 = 11 (underlined above).
Example 2:

Input: triangle = [[-10]]
Output: -10
