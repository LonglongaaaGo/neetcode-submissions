class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) ==0: return 0 
        if len(nums) ==1: return nums[0]

        min_ = nums[0]
        for i in range(1,len(nums)):
            min_ = min(min_,nums[i])

        return min_
        
        