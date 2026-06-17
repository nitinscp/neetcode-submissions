class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = 0
        for num in nums:
            total_sum += num
        if total_sum %2 != 0:
            return False
        target_sum = total_sum/2
        memo = {}
	
        def is_target_exist(target_sum, index):
            if target_sum == 0:
                return True
            if target_sum < 0:
                return False
            if index >= len(nums):
                return False
            
            if target_sum in memo:
                return memo[target_sum]
            
            target_found_using_current = is_target_exist(target_sum-nums[index], index+1)
            target_found_without_current = is_target_exist(target_sum, index+1)
            memo[target_sum] = target_found_using_current  or target_found_without_current 
            return memo[target_sum]
        return is_target_exist(target_sum, 0)

        