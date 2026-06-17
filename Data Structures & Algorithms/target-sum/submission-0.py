class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        memo = {}

        def solve(current_sum, index)-> int:

            if current_sum == target and index == len(nums):
                return 1
            if current_sum != target and index == len(nums):
                return 0
            
            state = (current_sum, index)
            if state in memo:
                return memo[state]
            

            choose_add = solve(current_sum + nums[index], index+1)

            choose_subtract = solve(current_sum - nums[index], index+1)

            memo[state] = choose_add + choose_subtract
            return memo[state]

        return solve(0,0)

        