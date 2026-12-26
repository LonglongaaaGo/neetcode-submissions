class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:return 0
        if len(nums) == 1: return 1

        set_ = set(nums)

        current_num = 0
        current_max = 0
        ans = 0

        for num in set_:
            if num-1 not in set_:
                current_num = num
                current_max = 1

                while current_num+1 in set_:
                    current_num+=1
                    current_max+=1
                    
                ans= max(ans,current_max)

        return ans


