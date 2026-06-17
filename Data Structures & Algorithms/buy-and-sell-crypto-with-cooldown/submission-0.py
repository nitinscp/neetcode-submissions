class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0
        self.memo = {}
        return self.solve(prices, 0,True)

    def solve(self, prices, index,can_buy)->int:
        if index >= len(prices):
            return 0
        
        state = (index,can_buy)
        if state in self.memo:
            return self.memo[state]
        
        skip = self.solve(prices, index+1, can_buy)
        
        if can_buy:
            buy = self.solve(prices, index+1, not can_buy) - prices[index]
            self.memo[state] = max(skip, buy)
        else:
            sell = self.solve(prices, index+2, not can_buy) + prices[index]
            self.memo[state] = max(skip, sell)
        return self.memo[state]

        