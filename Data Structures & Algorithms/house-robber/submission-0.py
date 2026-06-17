class Solution:
    def rob(self, nums: List[int]) -> int:
        total_house = len(nums)
        if total_house == 0:
            return 0
        if total_house == 1:
            return nums[0]
        if total_house == 2:
            return max(nums[0], nums[1])
        max_rob_amount = [0]*(total_house+1)
        
        max_rob_amount[1] = nums[0]
        
        for index in range(2, total_house+1):
            current_amount = nums[index-1]
            max_rob_amount[index] = max(max_rob_amount[index-1], max_rob_amount[index-2] + current_amount)
        return max_rob_amount[total_house]

        