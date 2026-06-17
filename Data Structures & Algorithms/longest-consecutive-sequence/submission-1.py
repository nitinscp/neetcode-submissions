from collections import defaultdict
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        all_nums_set = set(nums)
        
        largest_seq = 0

        for nums in all_nums_set:
            if nums-1 not in all_nums_set:
                count = 0
                start = nums
                while start in all_nums_set:
                    start  += 1
                    count += 1
                largest_seq = max(largest_seq, count)
        return largest_seq
'''
2 : 1 
20 : 1
4 : 1
10 : 1
3 : 2
4 : 3
5 : 5

'''
        