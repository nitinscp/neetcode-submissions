class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_price = prices[0]
        max_price = prices[0]

        for price in prices:
            if price < min_price :
                min_price = price
                max_price = price
                continue
            if price > max_price:
                max_price = price
                max_profit = max(max_profit, (max_price-min_price))
        return max_profit