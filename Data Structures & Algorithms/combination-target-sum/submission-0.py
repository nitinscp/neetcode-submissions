class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.result = []
        self._backtrack(nums, target, [], 0)
        return self.result
    def _backtrack(self, nums: List[int], remaining_sum:int, current_combination:List[int], start_index: int):
        if remaining_sum == 0:
            self.result.append(current_combination[:])
            return
        if remaining_sum < 0:
            return
        
        for index in range(start_index, len(nums)):
            num = nums[index]
            current_combination.append(num)
            self._backtrack(nums, remaining_sum-num, current_combination, index)
            current_combination.pop()

        