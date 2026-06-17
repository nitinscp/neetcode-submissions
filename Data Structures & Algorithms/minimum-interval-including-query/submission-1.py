class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key = lambda x:x[0])
        indexed_queries = [(query, index) for index, query in enumerate(queries)]
        sorted_queries = sorted(indexed_queries)
        
        result = [-1]*len(queries)
        
        min_heap = []
        interval_index = 0
        
        for query, index in sorted_queries:
            while interval_index < len(intervals) and intervals[interval_index][0] <= query:
                interval_length = intervals[interval_index][1] - intervals[interval_index][0] + 1
                heapq.heappush(min_heap,(interval_length, intervals[interval_index][1]))
                interval_index += 1
            while min_heap and min_heap[0][1] < query:
                heapq.heappop(min_heap)

            if min_heap:
                result[index] = min_heap[0][0]
        return result


        