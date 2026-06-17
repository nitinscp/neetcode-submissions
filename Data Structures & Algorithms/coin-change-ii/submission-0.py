class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
        def solve(index, amount):
            if amount == 0:
                return 1
            if amount < 0 or index >= len(coins):
                return 0
            state = (index,amount)
            if state in memo:
                return memo[state]
            count = 0
            used_coin = solve(index, amount-coins[index])
            skip_coin = solve(index+1, amount)
                
            memo[state] = used_coin + skip_coin
            return memo[state]
        return solve(0,amount)

        