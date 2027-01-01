class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # want to maximize proft, can buy once and sell once, don't have to make any transaction
        # if only one day in the prices list you can't make any transaction
        # return the maximum profit, you don't have to keep track of the buy and sell dates

        # BRUTE FORCE
        # I imagine looping through the list for each potential buy day and then each potential sell day after and keeping track of the current maximum profit would work fine

        # is there a better way... would a sliding window work?
        # start two pointers, if prices[j] - prices[i] > currentMax then move j, otherwise move them both
        # this won't work, if there is a high sale price, then a slightly lower one, and we move both pointers, if we then hit the maximum sell price we may have moved off of the optimal buy price. this only work if the sell prices are sorted after we find the optimal buy, but it's close
        # if instead of moving both pointers, if I find a sell price that is lower than my current buy price, move my buy price there

        maxProfit = 0
        buy = 0
        sell = 1
            
        while sell < len(prices):
            if prices[buy] < prices[sell]:
                maxProfit = max(maxProfit, prices[sell] - prices[buy])
            else:
                buy = sell
            sell += 1

        return maxProfit