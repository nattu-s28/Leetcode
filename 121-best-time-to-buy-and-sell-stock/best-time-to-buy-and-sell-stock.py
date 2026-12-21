class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mpro = float("-inf")
        cp = prices[0]
        for i in prices:
            mpro = max(mpro,i - cp)
            cp = min(cp,i)
        return mpro 