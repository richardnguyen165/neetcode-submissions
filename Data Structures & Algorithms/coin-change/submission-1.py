import math

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        
        all_totals = [-1] * (amount + 1)
        minimum_coin = min(coins)

        for i in range(0, amount + 1):
            if i in coins:
                all_totals[i] = 1
            elif i > minimum_coin:
                minimum_amount = math.inf
                for c in coins:
                    if c > i:
                        break
                    other_combs = all_totals[i - c]
                    if other_combs != -1:
                        minimum_amount = min(minimum_amount, other_combs + 1)
                if minimum_amount != math.inf:
                    all_totals[i] = minimum_amount
        
        print(all_totals)

        return all_totals[-1]
                