class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        j = 0
        best = 0
        while j <= len(prices)-1:
            if prices[i] >= prices[j]:
                i = j
                j+=1
            else:
                best = max(best, prices[j]-prices[i])
                j+=1
        return best
        # i, j = 0, prices[i], prices[j] = 5, best = 0
        
