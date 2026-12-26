class Solution:
    def rob(self, nums: List[int]) -> int:
        
        note = [-1]* len(nums)

        def dfs(idx,nums):
            if idx == 0 or idx == 1:
                return nums[idx]
            if idx < 0: return 0
            if note[idx] != -1: return note[idx]

            note[idx]  = max(dfs(idx-2,nums),dfs(idx-3,nums)) + nums[idx]
            
            return note[idx]

        max_ = max(dfs(len(nums)-1,nums),dfs(len(nums)-2,nums))

        return max_

        