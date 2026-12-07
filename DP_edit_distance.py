Here are the three Python implementations for Edit Distance (Levenshtein Distance)—commonly known as LeetCode 72—moving from brute-force recursion to optimal dynamic programming.

1. Recursion (Brute Force)

Tries all three operations (insert, delete, replace) whenever characters don't match.
• Time Complexity. \(O(3^{m+n})\) due to branching three ways at every mismatch.
• Space Complexity. O(m+n) for the recursion call stack.
python
def edit_distance_recursive(word1: str, word2: str) -> int:
    def solve(i: int, j: int) -> int:
        # Base cases: if one string is exhausted, insert/delete remaining chars of the other
        if i == len(word1):
            return len(word2) - j
        if j == len(word2):
            return len(word1) - i

        # Characters match: move both pointers with 0 cost
        if word1[i] == word2[j]:
            return solve(i + 1, j + 1)

        # Characters differ: take 1 + min of (Insert, Delete, Replace)
        insert_op = solve(i, j + 1)
        delete_op = solve(i + 1, j)
        replace_op = solve(i + 1, j + 1)
        
        return 1 + min(insert_op, delete_op, replace_op)

    return solve(0, 0)
Use code with caution.

2. Memoization (Top-Down DP)

Caches the results of solved (i, j) subproblems in a dictionary (or via @functools.lru_cache) to eliminate redundant branches.
• Time Complexity. \(O(m \times n)\).
• Space Complexity. \(O(m \times n)\) for the cache and recursion stack.
python
def edit_distance_memo(word1: str, word2: str) -> int:
    memo = {}

    def solve(i: int, j: int) -> int:
        if (i, j) in memo:
            return memo[(i, j)]
        
        if i == len(word1):
            return len(word2) - j
        if j == len(word2):
            return len(word1) - i

        if word1[i] == word2[j]:
            memo[(i, j)] = solve(i + 1, j + 1)
        else:
            insert_op = solve(i, j + 1)
            delete_op = solve(i + 1, j)
            replace_op = solve(i + 1, j + 1)
            memo[(i, j)] = 1 + min(insert_op, delete_op, replace_op)

        return memo[(i, j)]

    return solve(0, 0)


3. Tabulation (Bottom-Up DP)

Builds an (m+1) × (n+1) 2D table iteratively from the base cases up, removing recursion overhead. For a visual walkthrough of how the grid fills out, check out this AlgoMonster Edit Distance Guide.
• Time Complexity. \(O(m \times n)\).
• Space Complexity. \(O(m \times n)\) for the 2D table.
python
def edit_distance_tabulation(word1: str, word2: str) -> int:
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Base cases: transforming prefixes to/from an empty string
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    # Fill the table bottom-up
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i][j - 1],    # Insert
                    dp[i - 1][j],    # Delete
                    dp[i - 1][j - 1] # Replace
                )

    return dp[m][n]


Complexity Comparison


Approach	Time Complexity	Space Complexity	Notes
Recursion	\(O(3^{m+n})\)	O(m + n)	Times out on medium/long strings
Memoization	\(O(m \times n)\)	\(O(m \times n)\)	Intuitive top-down logic; uses call stack
Tabulation	\(O(m \times n)\)	\(O(m \times n)\)	Fastest runtime; avoids recursion limits

To print the exact sequence of edits, start at the bottom-right corner dp[m][n] and trace backward to dp[0][0], checking which neighboring cell produced the current cell's minimum cost.

How Backtracking Works

At any cell (i, j) moving backward:
• Characters Match (word1[i - 1] == word2[j - 1]): Move diagonally up-left to (i - 1, j - 1). No edit is recorded.
• Diagonal (dp[i][j] == dp[i - 1][j - 1] + 1): Move to (i - 1, j - 1) and record a Replace.
• Up (dp[i][j] == dp[i - 1][j] + 1): Move to (i - 1, j) and record a Delete from word1.
• Left (dp[i][j] == dp[i][j - 1] + 1): Move to (i, j - 1) and record an Insert from word2.
Because you trace from end to start, reverse the collected operations at the end.

Python Implementation

python
def edit_distance_with_steps(word1: str, word2: str):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # 1. Fill the DP table
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i][j - 1],    # Insert
                    dp[i - 1][j],    # Delete
                    dp[i - 1][j - 1] # Replace
                )

    # 2. Backtrack from dp[m][n] to dp[0][0]
    i, j = m, n
    operations = []

    while i > 0 or j > 0:
        # Case 1: Characters match (no operation needed)
        if i > 0 and j > 0 and word1[i - 1] == word2[j - 1]:
            i -= 1
            j -= 1
        # Case 2: Came from diagonal (Replace)
        elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:
            operations.append(f"Replace '{word1[i - 1]}' with '{word2[j - 1]}'")
            i -= 1
            j -= 1
        # Case 3: Came from above (Delete)
        elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            operations.append(f"Delete '{word1[i - 1]}'")
            i -= 1
        # Case 4: Came from left (Insert)
        else:
            operations.append(f"Insert '{word2[j - 1]}'")
            j -= 1

    operations.reverse()
    return dp[m][n], operations

# Example Usage
distance, steps = edit_distance_with_steps("horse", "ros")
print(f"Minimum Edits: {distance}")
for step in steps:
    print("-", step)
Use code with caution.

Example Output ("horse" → "ros")

text
Minimum Edits: 3
- Replace 'h' with 'r'
- Delete 'r'
- Delete 'e'
