class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        if amount == 0:
            return 0

        memo = {}

        self.min_coin_recursive(coins, amount, memo)

        return -1 if memo[amount] == float('inf') else memo[amount]
    
    def min_coin_recursive(self, coins, amount, memo)-> int:
        if amount == 0:
            return 0
        if amount < 0:
            return float('inf')
        
        if amount in memo:
            return memo[amount]
        min_coins = float('inf')

        for coin in coins:
            min_coin_required = self.min_coin_recursive(coins,amount-coin,memo)

            if min_coin_required != float('inf'):
                min_coins = min(min_coins, 1 + min_coin_required)
        memo[amount] = min_coins
        return memo[amount]        