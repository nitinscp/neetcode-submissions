class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return nums[0]
        min_product_so_far = nums[0]
        max_product_so_far = nums[0]
        overall_max = nums[0]
        
        for index in range(1, len(nums)):
            temp_max = max_product_so_far
            current_num = nums[index]
            max_product_so_far = max(current_num, temp_max *current_num, min_product_so_far * current_num)
            min_product_so_far = min(current_num, temp_max * current_num, current_num*min_product_so_far)
            overall_max = max(overall_max, max_product_so_far)
        return overall_max

        