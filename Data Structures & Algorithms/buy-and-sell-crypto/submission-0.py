class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for buy in range(len(prices)):
            for sell in range(len(prices) - 1, -1, -1):
                if sell <= buy:
                    break
                if profit < (prices[sell] - prices[buy]):
                    profit = prices[sell] - prices[buy]
        return profit