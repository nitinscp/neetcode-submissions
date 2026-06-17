class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], source: int, dst: int, k: int) -> int:
        prices = {airport_id: float('inf') for airport_id in range(n)}
        prices[source] = 0
        
        for _ in range(k+1):
            temp_prices = prices.copy()
            for from_id, to_id, cost in flights:
                if prices[from_id] + cost < temp_prices[to_id]:
                    temp_prices[to_id] = prices[from_id] + cost
            prices = temp_prices

        if prices[dst] == float('inf'):
            return -1
        
        return prices[dst]

        