class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = j = best = 0
        while j < len(prices):
            if prices[j] <= prices[i]:
                i = j
                j += 1
            else:
                best = max(prices[j] - prices[i], best)
                j+=1
        return best