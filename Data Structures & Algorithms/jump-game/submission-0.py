class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        n = len(nums)
        max_dis = 0 
        dis = 0
        for i in range(n):
            if i > max_dis: return False 
            dis = i + nums[i]
            max_dis = max(max_dis,dis)

        return True

