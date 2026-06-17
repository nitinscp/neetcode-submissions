class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        left, right = 0, len(nums)-1
        while left < right:
            elements_sum = nums[left] + nums[right]
            if elements_sum == target:
                return [left+1, right+1]
            elif elements_sum < target:
                left += 1
            elif elements_sum > target:
                right -= 1
        