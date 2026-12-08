class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        min_coins = {}

        def find_min(amt):
            if amt == 0:
                return 0
            elif amt in min_coins:
                return min_coins[amt]
            
            mc = 10001
            for coin in coins:
                if amt - coin >= 0:
                    mc = min(mc, 1 + find_min(amt - coin))
            
            min_coins[amt] = mc
            return mc
        
        result = find_min(amount)
        return -1 if result > 10000 else result
