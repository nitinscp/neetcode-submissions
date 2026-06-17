class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        total_house = len(nums)
        start_rob_first_house = self.rob_house_from(0,total_house-1, nums)
        start_rob_second_house = self.rob_house_from(1,total_house, nums)
        return max(start_rob_first_house, start_rob_second_house)
    def rob_house_from(self, start_index, end_index, nums)-> int:
        rob_till_previous_house = nums[start_index]
        rob_till_prevous_to_previous_house = 0
        max_rob = 0
        for index in range(start_index+1,end_index):
            rob_current_house = nums[index]
            max_rob = max(rob_till_prevous_to_previous_house  +rob_current_house , rob_till_previous_house )
            rob_till_prevous_to_previous_house = rob_till_previous_house
            rob_till_previous_house = max_rob 
        return rob_till_previous_house 

        