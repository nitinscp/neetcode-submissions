"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        start_time = []
        end_time = []
        for interval in intervals:
            start_time.append(interval.start)
            end_time.append(interval.end)
        start_time.sort()
        end_time.sort()

        index_start_time = index_end_time = 0
        day = max_day = 0

        while index_start_time < len(intervals):
            if start_time[index_start_time] < end_time[index_end_time]:
                day += 1
                index_start_time += 1
            else:
                day -= 1
                index_end_time += 1
            max_day = max(day,max_day)
        return max_day
            



        