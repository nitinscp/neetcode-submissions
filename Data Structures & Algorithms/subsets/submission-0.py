class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.all_subsets = []
        self._subset_helper(nums,[], 0)
        return self.all_subsets
    def _subset_helper(self,nums:List[int], current_subset:List[int],level):
        if level == len(nums):
            self.all_subsets.append(current_subset[:])
            return
        current_subset.append(nums[level])
        self._subset_helper(nums,current_subset,level+1)
        current_subset.pop()
        self._subset_helper(nums,current_subset,level+1)

        