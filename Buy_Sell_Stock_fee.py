714. Best Time to Buy and Sell Stock with Transaction Fee

You are given an array prices where prices[i] is the price of a given stock on the ith day, and an integer fee representing a transaction fee.

Find the maximum profit you can achieve. You may complete as many transactions as you like, but you need to pay the transaction fee for each transaction.

Note:

You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).
The transaction fee is only charged once for each stock purchase and sale.
 
Example 1:

Input: prices = [1,3,2,8,4,9], fee = 2
Output: 8
Explanation: The maximum profit can be achieved by:
- Buying at prices[0] = 1
- Selling at prices[3] = 8
- Buying at prices[4] = 4
- Selling at prices[5] = 9
The total profit is ((8 - 1) - 2) + ((9 - 4) - 2) = 8.
Example 2:

Input: prices = [1,3,7,5,10,3], fee = 3
Output: 6
 
 
 The optimal Python solution for LeetCode 714: Best Time to Buy and Sell Stock with Transaction Fee uses space-optimized dynamic programming in \(O(n)\) time and \(O(1)\) space.

Space-Optimized Dynamic Programming (Recommended)

python
from typing import List


class Solution:

  def maxProfit(self, prices: List[int], fee: int) -> int:
    # hold: max profit at the end of the day if we currently hold a share
    # cash: max profit at the end of the day if we do not hold a share
    hold = -prices[0]
    cash = 0

    for price in prices[1:]:
      # Either keep holding, or buy today using previous cash
      hold = max(hold, cash - price)
      # Either keep cash, or sell today's held share and pay the fee
      cash = max(cash, hold + price - fee)

    return cash

How It Works

• State Tracking. Instead of keeping a full 2D DP table, you only need two variables representing the two possible states at the end of each day: hold (holding a stock) and cash (not holding a stock).
• Initialization. On day 0, buying the stock leaves you with -prices[0] in hold, while doing nothing leaves you with 0 in cash.
• State Transitions. On each subsequent day, you update hold by deciding whether to keep your existing share or buy a new one (cash - price), and update cash by deciding whether to stay out of the market or sell your share minus the transaction fee (hold + price - fee).
• Order of Updates. Updating hold before cash within the same loop iteration is safe because buying and selling on the same day yields -fee (which is \(\le 0\)), meaning it will never artificially inflate cash.

Complexity Analysis

• Time Complexity. \(O(n)\), where \(n\) is the length of prices, because the array is traversed once.
• Space Complexity. \(O(1)\), since only two state variables are stored regardless of input size.

You can find the maximum profit from buying and selling stock with a transaction fee in O(n) time and O(1) space using dynamic programming to track two states on each day: holding a stock (hold) and not holding a stock (cash / profit).
The fee is paid once per completed buy-sell transaction, and you can only hold one share at a time. You can view the problem statement on LeetCode.

How It Works

On each day with price:
1. Cash (not holding): Either keep your current cash, or sell the stock you're holding and pay the fee:
cash = max(cash, hold + price - fee)
2. Hold (holding): Either keep holding your stock, or buy at price using your current cash:
hold = max(hold, cash - price)


Example Walkthrough

For prices = [1, 3, 2, 8, 4, 9] and fee = 2:
• Day 0 (1): cash = 0, hold = -1
• Day 1 (3): cash = max(0, -1 + 3 - 2) = 0, hold = max(-1, 0 - 3) = -1
• Day 2 (2): cash = max(0, -1 + 2 - 2) = 0, hold = max(-1, 0 - 2) = -1
• Day 3 (8): cash = max(0, -1 + 8 - 2) = 5, hold = max(-1, 5 - 8) = -1
• Day 4 (4): cash = max(5, -1 + 4 - 2) = 5, hold = max(-1, 5 - 4) = 1
• Day 5 (9): cash = max(5, 1 + 9 - 2) = 8, hold = max(1, 8 - 9) = 1
Final maximum profit: 8 (buy at 1, sell at 8 minus fee 2 = 5; buy at 4, sell at 9 minus fee 2 = 3; total 8).

def maxProfit(prices: list[int], fee: int) -> int:
    if not prices:
        return 0

    cash = 0
    hold = -prices[0]

    for price in prices[1:]:
        cash = max(cash, hold + price - fee)
        hold = max(hold, cash - price)

    return cash