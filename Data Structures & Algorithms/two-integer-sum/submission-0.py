class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        

        dict_ = {}

        for i,num in enumerate(nums):
            
            residual = target - num
            if residual in  dict_.keys():
                return [dict_[residual], i]

            dict_[num] = i
