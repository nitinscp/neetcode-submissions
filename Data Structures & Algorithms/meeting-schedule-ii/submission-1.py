"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) < 2:
            return len(intervals)
        intervals.sort(key = lambda x: x.start)
        min_heap = []
        min_days_require = 0
        for index in range(len(intervals)):
            current_interval = intervals[index]
            while min_heap and min_heap[0] <= current_interval.start:
                heapq.heappop(min_heap)
            heapq.heappush(min_heap, current_interval.end)
            min_days_require = max(min_days_require, len(min_heap))
        return min_days_require


        