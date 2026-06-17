class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        output = []

        #break it into three steps

        #Phase 1:
        index = 0
        n = len(intervals)
        while index < n and intervals[index][1] < newInterval[0] :
            output.append(intervals[index])
            index += 1

        #Phase 2:

        while index < n and intervals[index][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[index][0])
            newInterval[1] = max(newInterval[1], intervals[index][1])
            index += 1
        
        output.append(newInterval)
        #Phase 3:
        while index < n:
            output.append(intervals[index])
            index += 1
        return output
        