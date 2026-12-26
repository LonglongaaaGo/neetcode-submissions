class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        n = len(nums)
        max_dis = 0 
        dis = 0
        for i in range(n):
            if i > max_dis: return False 
            max_dis = max(max_dis,i + nums[i])
            if max_dis > n-1: return True

        return True

