class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        n = len(nums)
        arr = [0]*n
        pre = nums[0]
        max_ = nums[0]
        for i in range(1,n):
            pre = max(pre + nums[i], nums[i])
            max_ = max(max_,pre)
        return max_
            
            

            

