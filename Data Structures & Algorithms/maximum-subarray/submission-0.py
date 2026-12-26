class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        n = len(nums)
        left,right = -1,0
        sum_ = 0
        max_ = -11000
        while left < right and right < n:
            right+=1
            sum_ += nums[right-1]
            max_ = max(max_,sum_)                
            while sum_<0 and left < right:
                left+=1
                sum_ -= nums[left]

        return max_
            
            

            

