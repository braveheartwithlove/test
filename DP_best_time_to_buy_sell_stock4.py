Best Time to Buy and Sell Stock IV #9 Most Asked
Hard

Dynamic Programming
You are given an integer array prices where prices[i] is the price of a given stock on the ith day, and an integer k.

Find the maximum profit you can achieve. You may complete at most k transactions: i.e. you may buy at most k times and sell at most k times.

Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

Example 1:

Input: k = 2, prices = [2,4,1]
Output: 2
Explanation: Buy on day 1 (price = 2) and sell on day 2 (price = 4), profit = 4-2 = 2.
Example 2:

Input: k = 2, prices = [3,2,6,5,0,3]
Output: 7
Explanation: Buy on day 2 (price = 2) and sell on day 3 (price = 6), profit = 6-2 = 4. Then buy on day 5 (price = 0) and sell on day 6 (price = 3), profit = 3-0 = 3.

from typing import List


class Solution:

  def maxProfit(self, k: int, prices: List[int]) -> int:
    n = len(prices)
    if not prices or k == 0:
      return 0

    # Optimization: If k >= n // 2, we can make as many transactions as we want.
    # This reduces the problem to Best Time to Buy and Sell Stock II (greedy approach).
    if k >= n // 2:
      return sum(
          max(prices[i + 1] - prices[i], 0) for i in range(n - 1)
      )  #

    # cost[t] = min effective cost to buy the stock for the t-th transaction
    # profit[t] = max profit after completing at most t transactions
    cost = [float('inf')] * (k + 1)  #
    profit = [0] * (k + 1)  #

    for price in prices:
      for t in range(1, k + 1):
        # Reinvest previous profit to lower the effective purchase price
        cost[t] = min(cost[t], price - profit[t - 1])  #
        # Maximize profit by either holding or selling at the current price
        profit[t] = max(profit[t], price - cost[t])  #

    return profit[k]  #
