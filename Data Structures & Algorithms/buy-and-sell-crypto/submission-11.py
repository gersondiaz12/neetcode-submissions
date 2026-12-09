class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        l, r = 0, 1

        while r < len(prices):
            if prices[r] > prices[l]:
                res = max(res, prices[r] - prices[l]) # 6
            else:
                l = r
            r += 1
        
        return res