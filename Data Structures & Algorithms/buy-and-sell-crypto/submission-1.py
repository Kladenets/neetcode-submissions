class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        minBuy = prices[0]

        for currSell in prices:
            maxProfit = max(maxProfit, currSell - minBuy)
            minBuy = min(minBuy, currSell)

        return maxProfit