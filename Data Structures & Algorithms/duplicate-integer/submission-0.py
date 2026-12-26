class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        nums.sort()

        pre = -1
        for i in range(len(nums)):
            now = nums[i]
            if pre == now: return True

            pre = now
        return False
