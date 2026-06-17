class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        output = [] 
        for index in range(len(queries)):
            min_length = float('inf')
            query = queries[index]
            not_found = True
            for interval in intervals:
                if interval[0] <= query <= interval[1]:
                    not_found = False
                    interval_length = interval[1] - interval[0] + 1
                    min_length = min(interval_length, min_length)
            min_length = -1 if not_found else min_length
            output.append(min_length)
        return output

        