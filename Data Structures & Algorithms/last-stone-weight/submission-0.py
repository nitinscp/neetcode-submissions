class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
            max_heap = []
            for stone in stones:
                heapq.heappush(max_heap, -stone)
            
            while len(max_heap) > 1:
                first_heaviest_weight = -heapq.heappop(max_heap)
                second_heaviest_weight = -heapq.heappop(max_heap)
                if first_heaviest_weight == second_heaviest_weight:
                    continue
                diff = first_heaviest_weight - second_heaviest_weight
                heapq.heappush(max_heap, -diff)
            return -max_heap[0] if len(max_heap) > 0 else 0

        