class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        overlap_interval_counts = 0
        intervals.sort(key = lambda x: x[0])
        previous_end_time = intervals[0][1]
        for index in range(1, len(intervals)):
            current_interval = intervals[index]
            if previous_end_time > current_interval[0]:
                previous_end_time = min(previous_end_time, current_interval[1])
                overlap_interval_counts += 1
            else :
                previous_end_time = current_interval[1]
        return overlap_interval_counts
