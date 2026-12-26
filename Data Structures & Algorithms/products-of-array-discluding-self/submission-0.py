class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        notebook = [[-1]*len(nums) for i in range(len(nums))]
        
        out = []
        for i in range(len(nums)):
            if i == 0:
                tmp = self.dp(i+1,len(nums)-1,nums,notebook)
            elif i == len(nums)-1:
                tmp = self.dp(0,len(nums)-2,nums,notebook)
            else:
                tmp = self.dp(0,i-1,nums,notebook) * self.dp(i+1,len(nums)-1,nums,notebook)

            out.append(tmp)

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


