class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) ==0: return 0 
        if len(nums) ==1: return nums[0]

        min_ = self.findmin(0,len(nums)-1,nums)

        return min_

    def findmin(self,left,right,nums):
        if left == right: return nums[left]

        mind = int((left+right)/2)

        left_min = self.findmin(left,mind,nums)
        right_min = self.findmin(mind+1,right,nums)

        return min(left_min,right_min)

        
        