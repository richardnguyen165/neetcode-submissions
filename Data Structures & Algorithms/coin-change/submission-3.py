import math

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # Top Down
        if amount == 0:
            return 0

        cache = {}
        min_coin = min(coins)

        for c in coins: 
            cache[c] = 1

        def coinChangeRecurse(current_amount):
            if current_amount in cache:
                return cache[current_amount]
            if current_amount < min_coin:
                cache[current_amount] = -1
                return -1

            current_combination = math.inf
            for c in coins:
                if c > current_amount:
                    break
                result = coinChangeRecurse(current_amount - c)
                if result != -1:
                    current_combination = min(result + 1, current_combination)
            
            if current_combination == math.inf:
                cache[current_amount] = -1
                return -1
            else:
                cache[current_amount] = current_combination
                return current_combination
            
        return coinChangeRecurse(amount)