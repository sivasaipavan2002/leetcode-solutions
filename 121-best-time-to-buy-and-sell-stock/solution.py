class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        cheapest = prices[0]
        best = 0
        for i in prices:
            cheapest = min(cheapest, i)
            profit = i - cheapest
            best = max(best ,profit )
        return best


        