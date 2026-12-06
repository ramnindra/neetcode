class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buyPrice = float('inf')
        sellPrice = float('-inf')
        profit = 0
        for price in prices:
            if price < buyPrice:
                buyPrice = price
                sellPrice = float('-inf')
                continue
            if price > sellPrice:
                sellPrice = price
                profit = max(profit, sellPrice - buyPrice)
        #profit = max(profit, sellPrice - buyPrice)
        return profit