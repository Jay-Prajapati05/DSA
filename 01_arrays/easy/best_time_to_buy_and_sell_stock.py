"""
Problem   : Best Time to Buy and Sell Stock
Platform  : LeetCode #121
Link      : https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description/
Difficulty: Easy
Pattern   : One Pass (track minimum so far)
Date      : 2026-12-10

Approach:
  1. Brute force: check every buy-sell pair -> O(n^2)
  2. Optimized: start with min_price = infinity and profit = 0
  3. For each price: if it is lower than min_price, update min_price
  4. Otherwise, profit = max(profit, price - min_price)
  5. After the loop ends, return profit

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - The sell day must come AFTER the buy day, so we use the minimum so far
  - If no profit is possible, return 0 (never a negative number)
"""

class Solution:
    def maxProfit(self, prices):
        min_price = float("inf")
        profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            else:
                profit = max(profit, price - min_price)

        return profit


if __name__ == "__main__":
    assert Solution().maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert Solution().maxProfit([7, 6, 4, 3, 1]) == 0
    print("All tests passed")