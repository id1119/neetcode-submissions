class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left = 0
        profit = 0
        for right in range(1,len(prices)):
            if prices[left]>prices[right]:
                left = right
            elif prices[right] - prices[left] > profit:
                profit = prices[right] - prices[left]
        return profit