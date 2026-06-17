class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def findLIS(index, prev_element)-> int:
            if index == len(nums):
                return 0

            key = (prev_element, index)
            if key in memo:
                return memo[key]
            
            not_included = findLIS(index+1, prev_element)
            
            included = 0
            if prev_element < nums[index]:
                included = 1 + findLIS(index+ 1, nums[index])
            
            memo[key] = max(included, not_included)
            return memo[key]
            
        memo = {}
        return findLIS(0,float('-inf'))

        