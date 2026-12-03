class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        N = len(prices)
        if N <= 1:
            return 0

        # States: 
        # HOLD: You currently have a coin
        # FREE: You currently don't have a coin and you can buy one
        # WAIT: You currently don't have a coin but you can't buy one (cooldown period)
        # Transitions (on day i):
        # HOLD --nothing--> HOLD: Costs 0
        # FREE --buy------> HOLD: Costs -p[i]
        # HOLD --sell-----> WAIT: Costs p[i]
        # WAIT --nothing--> FREE: Costs 0
        # FREE --nothing--> FREE: Costs 0

        # We will store the max profit for each state at step i-1
        # (before the state transition loop runs for day i)

        # Before we start, we can only be in FREE state
        hold = -5001
        wait = -5001
        free = 0

        for p in prices:
            new_hold = max(hold, free - p)
            new_wait = hold + p
            new_free = max(wait, free)

            hold, wait, free = new_hold, new_wait, new_free
        
        # Being in HOLD state can't maximize profit since it always makes sense to
        # sell the coin by the end (since all p[i] >= 0)
        return max(wait, free)
