class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buyPrice = float('inf')
        profit = 0
        for price in prices:
            buyPrice = min(price, buyPrice)
            profit = max(profit, price - buyPrice)
        return profit