class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_p=float('inf')
        max_p=0
        total=0
        for p in prices:
            if p<min_p:
                min_p=p
            else:
                total+=(p-min_p)
                min_p=p
        return total
