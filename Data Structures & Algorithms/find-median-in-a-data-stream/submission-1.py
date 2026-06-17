class MedianFinder:

    def __init__(self):
        self.min_heap = [] # stores the second half
        self.max_heap = [] # stores the first half

    def addNum(self, num: int) -> None:
        heapq.heappush(self.max_heap, -num)
        largest_num_small_half = -heapq.heappop(self.max_heap)
        #move this largest num inside other half 
        heapq.heappush(self.min_heap, largest_num_small_half)

        if len(self.min_heap) > len(self.max_heap) :
            smallest_in_larger_half = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -smallest_in_larger_half)

            
    def findMedian(self) -> float:
        
        if len(self.min_heap) > len(self.max_heap):
            return self.min_heap[0]
        elif len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        return (self.min_heap[0] - self.max_heap[0])/2
        
        