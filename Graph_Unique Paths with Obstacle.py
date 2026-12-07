class Solution:
    def uniquePathswithObstacles(self, obstacleGrid:list[list[int]]) -> int:
        # Recursive Solution
        # Time: O(2^(m*n))
        # Space: O(m*n)
        g = obstacleGrid
        if g[0][0]==1: return 0
        m,n = len(g), len(g[0])

        def num_paths(i, j):
            if g[i][j] == 1: return 0
            #starting coner, set to 1
            if i==0 and j==0: return 1

            #first row
            if i==0: num_up = 0
            else: num_up = num_paths(i-1, j)

            #first col
            if j==0: num_left = 0
            else: num_left = num_paths(i, j-1)

            return num_left + num_up

        return num_paths(m-1, n-1)

class Solution:
    def uniquePathswithObstacles(self, obstacleGrid:list[list[int]]) -> int:
        # Top Down DP (Memoization)
        # Time: O(m*n)
        # Space: O(m*n)
        g = obstacleGrid
        if g[0][0]==1: return 0
        m,n = len(g), len(g[0])

        memo = {(0,0): 1}

        def num_paths(i, j):
            if g[i][j] == 1: return 0
            #starting coner, set to 1
            if i==0 and j==0: return 1

            #first row
            if i==0: num_up = 0
            else:
                if (i-1,j) not in memo:
                    memo[i-1,j] = num_paths(i-1, j)
                num_up = num_paths(i-1, j)

            #first col
            if j==0:
                num_left = 0
            else:
                if (i,j-1) not in memo:
                    memo[i,j-1] = num_paths(i,j-1)
                num_left = num_paths(i, j-1)

            return num_left + num_up

        return num_paths(m-1, n-1)

class Solution:
    def uniquePathswithObstacles(self, obstacleGrid:list[list[int]]) -> int:
        # Top Down DP (Memoization)
        # Time: O(m*n)
        # Space: O(m*n)
        g = obstacleGrid

        if g[0][0]==1: return 0
        m,n = len(g), len(g[0])

        #initializatin
        g[0][0] = 1

        for i in range(1, m):
            for j in range(1, n):
                if i==0 and j==0:
                    continue
                if g[i][j]==1:
                    g[i][j] = 0
                else:
                    num_up = g[i-1][j] if i>0 else 0
                    num_left = g[i][j-1] if j>0 else 0
                    g[i][j] = num_up + num_left

        return g[m-1][n-1]

