class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left, right = 0, 1
        max_profit = 0

        while right < len(prices):
            cur_profit = prices[right] - prices[left]
            if prices[left] < prices[right]:
                max_profit = max(max_profit, cur_profit)
            else:
                left = right
            right += 1
        return max_profit