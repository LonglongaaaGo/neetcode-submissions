class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        prefix = 1
        suffix = 1
        res = nums[0]
        for i in range(n):
            prefix = (prefix or 1)*nums[i]
            suffix = (suffix or 1)*nums[n-i-1]
            res = max(res,prefix,suffix)
        
        return res

            

        