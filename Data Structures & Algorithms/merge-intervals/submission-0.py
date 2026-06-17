class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        output = []
        intervals.sort()
        merged_interval = intervals[0]
        
        for index in range(1,len(intervals)):
            current_interval = intervals[index]
            if current_interval[0] <= merged_interval[1]:
                merged_interval[0] = min(current_interval[0], merged_interval[0])
                merged_interval[1] = max(current_interval[1], merged_interval[1])
            else:
                output.append(merged_interval)
                merged_interval = current_interval
        output.append(merged_interval)
        return output

        