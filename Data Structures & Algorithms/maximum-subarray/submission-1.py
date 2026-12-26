class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        n = len(nums)
        left,right = 0,0
        sum_ = 0
        max_ = float('-inf')
        while right < n:
            sum_ += nums[right]
            right+=1
            max_ = max(max_,sum_)                
            while sum_<0 and left <= right:
                sum_ -= nums[left]
                left+=1


        return max_
            
            

            

