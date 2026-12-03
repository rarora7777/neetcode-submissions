class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        N = len(prices)
        if N==0:
            return 0

        prev = prices[0]
        buy_price = prices[0]
        profit = 0

        for i in range(1, N):
            cur = prices[i]
            next = 0 if i == N - 1 else prices[i+1]
            # local minimum: buy
            if cur <= prev and cur <= next:
                buy_price = cur
            elif cur > prev and cur >= next:
                sell_price = cur
                profit += (sell_price - buy_price)

            prev = cur
        
        return profit