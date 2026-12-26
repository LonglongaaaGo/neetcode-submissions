class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0: return 0
        if len(nums) == 1: return 1

        nums.sort()
        n = len(nums)
        max_ans = 1
        tmp_ans = 1
        for i in range(1,n):
            if nums[i-1] == nums[i]: continue
            if nums[i-1]+1 == nums[i]:
                tmp_ans+=1
            else:
                tmp_ans = 1

            max_ans = max(max_ans, tmp_ans)

        return max_ans


