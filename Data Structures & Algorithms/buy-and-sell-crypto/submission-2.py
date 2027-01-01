class Solution:
    # Feels close, I think if I track the maxProfit and the minimum buy price, because the list can be split into sub lists, moving left to right (forward in time), each time the minimum buy price resets, we start a new section until we hit the next minimum buy price, because buying at a lower price will always have the potential to be better, and if it's not we have the old maximum profit we already tracked

    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        minBuy = prices[0]

        for currSell in prices:
            maxProfit = max(maxProfit, currSell - minBuy)
            minBuy = min(minBuy, currSell)

        return maxProfit