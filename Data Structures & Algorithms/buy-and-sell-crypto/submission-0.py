class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        L = 0
        R = 1
        total = 0
      
        while R < len(prices):
            if prices[R] < prices[L]:
                L = R
            else:
                total=max(total,(prices[R] - prices[L]))
            R+=1
        return total
                
