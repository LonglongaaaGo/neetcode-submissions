class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums) < k: return nums
        
        dict_ = {}
        out_list = set()
        for i in nums:
            dict_[i] = dict_.get(i,0)+1
        
        unique_nums = list(dict_.keys())
        unique_nums.sort(key = lambda x: -dict_[x])
        

        return unique_nums[:k]
