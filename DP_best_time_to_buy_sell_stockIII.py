Best Time to Buy and Sell Stock III #7 Most Asked
Hard

Arrays
Dynamic Programming
You are given an array prices where prices[i] is the price of a given stock on the ith day.

Find the maximum profit you can achieve. You may complete at most two transactions.

Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

Example 1:

Input: prices = [3,3,5,0,0,3,1,4]
Output: 6
Explanation: Buy on day 4 (price = 0) and sell on day 6 (price = 3), profit = 3-0 = 3.
Then buy on day 7 (price = 1) and sell on day 8 (price = 4), profit = 4-1 = 3.
Example 2:

Input: prices = [1,2,3,4,5]
Output: 4
Explanation: Buy on day 1 (price = 1) and sell on day 5 (price = 5), profit = 5-1 = 4.
Note that you cannot buy on day 1, buy on day 2 and sell them later, as you are engaging multiple transactions at the same time. You must sell before buying again.
Example 3:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transaction is done, i.e. max profit = 0.


The optimal Python solution for LeetCode 123: Best Time to Buy and Sell Stock III uses an O(n) time and O(1) space state-machine approach.

Optimal Python Code (O(n) Time, O(1) Space)

python
from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        
        first_buy = float('inf')
        first_profit = 0
        second_buy = float('inf')
        second_profit = 0
        
        for price in prices:
            # 1. Minimize the cost of the first purchase
            first_buy = min(first_buy, price)
            # 2. Maximize profit after the first sale
            first_profit = max(first_profit, price - first_buy)
            # 3. Minimize effective cost of the second purchase by reinvesting first_profit
            second_buy = min(second_buy, price - first_profit)
            # 4. Maximize total profit after the second sale
            second_profit = max(second_profit, price - second_buy)
            
        return second_profit


How It Works

Instead of tracking days or splitting the array in half, this solution treats the two transactions as a continuous sequence of four states:
• first_buy: Tracks the lowest stock price seen so far.
• first_profit: Tracks the maximum profit achievable from a single transaction up to the current day.
• second_buy: Tracks the lowest effective cost of buying a second stock. By subtracting first_profit from the current price, we fold the gains of the first trade directly into the cost basis of the second.
• second_profit: Tracks the maximum combined profit after completing the second sale.
Note: Even if the optimal strategy is to make only one transaction (or zero), second_profit naturally carries over the value from first_profit because price - (price - first_profit) == first_profit.

Complexity & Resources

• Time Complexity: O(n), where n is the length of prices, as it requires only a single pass through the list.
• Space Complexity: O(1), using only four scalar variables regardless of input size.
• Practice & Explanations: You can test this directly on LeetCode or review the full dynamic programming state transitions on AlgoMonster.

from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        
        n =len(prices)
        left = [0]*n
        right = [0]*n
        
        minn=prices[0]
        for i in range(1,n):
            minn= min(minn, prices[i])
            left[i] = max (left[i-1],prices[i] - minn)

        maxx=prices[n-1]
        for i in range(n-2,-1,-1):
            maxx= min(maxx, prices[i])
            right[i] = max (right[i+1], maxx-prices[i])
            
        best =0
        for i in range(n):
            best = max(best, left[i] + right[i])
            
        return best
            
        