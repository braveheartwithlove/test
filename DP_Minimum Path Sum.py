
64. Minimum Path Sum
Given a m x n grid filled with non-negative numbers, find a path from top left to bottom right, which minimizes the sum of all numbers along its path.

Note: You can only move either down or right at any point in time.

Example 1:
Input: grid = [[1,3,1],[1,5,1],[4,2,1]]
Output: 7

Explanation: Because the path 1 → 3 → 1 → 1 → 1 minimizes the sum.
Example 2:
Input: grid = [[1,2,3],[4,5,6]]
Output: 12

#brute force recursion: T O(2^(m*n))
class Solution:
    def minPathSum(self,grid:list[list[]]) -> int:
        m,n = len(grid),len(grid[0])

        def helper(i,j):
            from_left,from_up = None,None
            if j!=0: from_left = helper(i,j-1)
            if i!=0: from_up = helper(i-1,j)

            if from_left is not None and from_up is not None:
                return grid[i][j]+min(from_left,from_up)
            elif from_left is not None:
                return grid[i][j]+from_left
            elif from_up is not None:
                return grid[i][j]+from_up
            else:
                return grid[i][j]

        return helper(m-1,n-1)

#Top down memorization : T O(m*n)
class Solution:
    def minPathSum(self,grid:list[list[]]) -> int:
        m,n = len(grid),len(grid[0])

        memo = {(0,0): grid[0][0]}

        def helper(i,j):
            from_left,from_up = None,None
            if j!=0:
                if (i,j-1) in memo:
                    from_left = memo[i,j-1]
                else:
                    from_left = helper(i,j-1)
                    memo[(i,j-1)] = from_left

            if i!=0:
                if (i-1,j) in memo:
                    from_up = memo[i-1,j]
                else:
                    from_up = helper(i-1,j)
                    memo[(i-1,j)] = from_up

            if from_left is not None and from_up is not None:
                return grid[i][j]+min(from_left,from_up)
            elif from_left is not None:
                return grid[i][j]+from_left
            elif from_up is not None:
                return grid[i][j]+from_up
            else:
                return grid[i][j]

        return helper(m-1,n-1)

#Bottome up Tab : T O(m*n)
class Solution:
    def minPathSum(self,grid:list[list[]]) -> int:
        m,n = len(grid),len(grid[0])

        dp=[]
        for _ in range(m):
            dp.append([0]*n)

        for i in range(m):
            for j in range(n):
                from_left, from_up = None, None
                if j !=0: from_left = dp[i][j-1]
                if i !=0: from_up = dp[i-1][j]


                if from_left is not None and from_up is not None:
                    dp[i][j] = grid[i][j] + min(from_left,from_up)
                elif from_left is not None:
                    dp[i][j] = grid[i][j] + from_left
                elif from_up is not None:
                    dp[i][j] = grid[i][j] + from_up
                else:
                    dp[i][j] = grid[i][j]

        return dp[m-1][n-1]


#Bottome up Tab : T O(m*n), Space: O(1)
class Solution:
    def minPathSum(self,grid:list[list[]]) -> int:
        m,n = len(grid),len(grid[0])


        for i in range(m):
            for j in range(n):
                #do nothing at the starting point
                if i==0 and j==0:
                    continue
                #top row
                elif i==0:
                    grid[i][j] += grid[i][j-1]

                #first column
                elif j==0:
                    grid[i][j] += grid[i-1][j]

                #all others
                else:
                    grid[i][j] += min(grid[i][j-1],grid[i-1][j])

        return grid[m-1][n-1]

