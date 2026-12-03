class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        N = len(prices)
        if N <= 1:
            return 0

        # max_profit[i][:] max profit starting at day i
        # 2nd index: 0: buying a coin is not allowed today, 1: buy allowed
        max_profit = [[0, 0] for _ in range(N+1)]

        for i in range(N-1, -1, -1):
            for can_buy in [0, 1]:
                nothing = max_profit[i+1][can_buy] if i+1 < N else 0
                if can_buy:
                    buy = max_profit[i+1][0] - prices[i] if i+1 < N else -prices[i]
                    max_profit[i][1] = max(buy, nothing)
                else:
                    sell = max_profit[i+2][1] + prices[i] if i+2 < N else prices[i]
                    max_profit[i][0] = max(sell, nothing)

        return max_profit[0][1]

