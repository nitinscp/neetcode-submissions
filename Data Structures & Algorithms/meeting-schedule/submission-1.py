"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) <= 1:
            return True
        intervals.sort(key = lambda x : x.start)
        previous_end = intervals[0].end	
        for index in range(1, len(intervals)):
            current_interval = intervals[index]
            if current_interval.start < previous_end:
                return False
            previous_end = current_interval.end
        return True


