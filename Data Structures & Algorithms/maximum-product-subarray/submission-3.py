class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        res = nums[0]
        cur_max = res
        cur_min = res

        for num_ in nums[1:]:
            if num_<0:
                cur_max,cur_min = cur_min,cur_max

            cur_max = max(cur_max* num_,num_)
            cur_min = min(cur_min* num_,num_)
            res = max(res,cur_max,cur_min)
        
        return res
            

        