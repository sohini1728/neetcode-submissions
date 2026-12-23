class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #choose cheapest day to buy and most expensive day to sell
        #pairs of each one 
        cheapestPrice = prices[0]
        maxProfit = 0
        for i in prices: 
            if (i < cheapestPrice): 
                cheapestPrice = i
            maxProfit = max(maxProfit, i - cheapestPrice)
        return maxProfit