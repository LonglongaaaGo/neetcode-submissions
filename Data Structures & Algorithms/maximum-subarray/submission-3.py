class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        n = len(nums)
        max_ = float('-inf')

        arr = [0]*n
        arr[0] = nums[0]
        for i in range(1,n):
            arr[i] = max(arr[i-1] + nums[i],nums[i])
            
        return max(arr)
            
            

            

