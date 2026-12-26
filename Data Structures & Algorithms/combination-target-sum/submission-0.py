class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        #
        self.ans = []
        nums.sort()
        list_ = []
        self.backtrack(nums,0,list_,target)
        return self.ans


    def backtrack(self,nums,idx,list_,target):
        
        if target == 0:
            self.ans.append(list_.copy())
            return
        elif target < 0: 
            return 

        for i in range(idx,len(nums)):
            if target-nums[i]<0: continue
            list_.append(nums[i])
            self.backtrack(nums,i,list_,target-nums[i])
            list_.pop(-1)








        