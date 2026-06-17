class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        self.result = []
        self._backtrack(candidates, target, 0, [])
        return self.result
    def _backtrack(self, nums:List[int], remaining_target:int, start_index:int, current_combination:List[int]):
        if remaining_target == 0:
            self.result.append(current_combination[:])
            return
        if remaining_target < 0:
            return
        
        for index in range(start_index, len(nums)):
            if index > start_index and nums[index] == nums[index-1]:
                continue
            num = nums[index]
            
            current_combination.append(num)

            self._backtrack(nums, remaining_target-num, index+1,current_combination)
            current_combination.pop()
        
        