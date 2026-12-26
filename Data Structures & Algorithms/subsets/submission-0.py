class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        self.final_ = []
        ans = []
        self.sub(nums,0,ans)

        return self.final_

    def sub(self, nums,idx,ans):
        self.final_.append(ans.copy())

        for i in range(idx,len(nums)):
            
            ans.append(nums[i])
            self.sub(nums,i+1,ans)
            ans.pop(-1)
            



