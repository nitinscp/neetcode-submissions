class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        #Sort the array
        nums.sort()

        #loop through nums array and pick one element
        for index in range(len(nums)-2):
            first_num = nums[index]

            if first_num > 0:
                break

            if index > 0 and nums[index] == nums[index-1]:
                continue

            left = index+1
            right = len(nums)-1
            
            while left < right:

                triplet_sum = first_num + nums[left] + nums[right]

                if triplet_sum < 0:
                    left += 1
                elif triplet_sum > 0:
                    right -= 1
                else:
                    triplets.append([first_num, nums[left], nums[right]])

                    while left < right and nums[left] == nums[left+1]:
                        left += 1
                    
                    while left < right and nums[right-1] == nums[right]:
                        right -= 1
                    
                    left += 1
                    right -= 1
        return triplets