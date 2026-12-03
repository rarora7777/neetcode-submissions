class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Track m(i) = min(0..i-1)
        # Track M(i) = max(0..i)
        # Return max(0, max_i(M(i) - m(i)))

        if len(prices) == 0:
            return 0

        arr_min = prices[0]
        
        max_profit = 0
        for i in range(1, len(prices)):
            arr_min = min(arr_min, prices[i-1])
            profit = prices[i] - arr_min
            max_profit = max(max_profit, profit)
        
        return max_profit
        