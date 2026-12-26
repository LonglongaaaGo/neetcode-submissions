class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        n = len(nums)
        note = [-1]*(n+1)
        def dfs(idx):
            
            if idx == 0:  return 1
            if note[idx] != -1: return note[idx]

            max_ = 1
            for i in range(idx):
                if nums[i]<nums[idx]:
                    ans = dfs(i)+1    
                
                    if ans > max_:
                        max_ = ans

            note[idx] = max_
            return note[idx] 

        ans = max(dfs(i) for i in range(n))

        return ans
