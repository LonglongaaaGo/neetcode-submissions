class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums: return 0
        n = len(nums)
        if n == 1: return nums[0]
        if n == 2: return max(nums[0],nums[1])

        note = [-1] * len(nums)
        def dfs(idx,end,nums):

            if idx == end or idx == end+1:
                return nums[idx]
            if idx<end: return 0
            if note[idx] != -1: return note[idx]

            note[idx] = max(dfs(idx-2,end,nums),dfs(idx-3,end,nums)) + nums[idx]

            return note[idx]
        note = [-1] * n
        max_1 = dfs(len(nums)-1,1,nums)
        note = [-1] * n
        max_2 = max(dfs(len(nums)-2,0,nums),dfs(len(nums)-3,0,nums))
        max_ = max(max_1,max_2)
        return max_





