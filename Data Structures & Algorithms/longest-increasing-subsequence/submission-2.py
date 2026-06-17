class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1]*len(nums)
        for index in range(0, len(nums)):
            dp[index]
            for j in range(0,index):
                if nums[index] > nums[j]:
                    dp[index] = max(dp[index], dp[j] + 1)

        return max(dp)        