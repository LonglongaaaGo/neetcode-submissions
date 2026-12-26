class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        out = [1]*n
        
        left = 1
        for i in range(n):
            out[i] = out[i]*left
            left*=nums[i]
        right = 1
        for i in range(n-1,-1,-1):
            out[i] = out[i]*right
            right*=nums[i]

        return out


    def dp(self, start, end,nums,notebook):
        if start > end: return 1
        if start == end: return nums[start]

        if notebook[start][end]!= -1: return notebook[start][end]
 
        mid = int((start + end)/2)
        left = self.dp(start, mid,nums,notebook)
        right= self.dp(mid+1,end, nums,notebook)

        notebook[start][end] = left * right
        return notebook[start][end]


