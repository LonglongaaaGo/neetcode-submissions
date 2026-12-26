class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        if n<3: return []
        nums.sort()

        set_ = set()
        ans = []
        for i in range(n):
            if i>0 and nums[i] == nums[i-1]: continue
            if nums[i]>0:break
            
            ans_ = self.twoSum(-nums[i], i+1, nums)
            for a in ans_:
                
                a.append(nums[i])
                id_ = "".join(str(a))
                if id_ in set_: continue
                set_.add(id_)
                ans.append(a)

        return ans

    

    def twoSum(self, tar_num, jup_idx, nums):
        n = len(nums)
        if n<3: return []
        
        # dit_ = {}
        ans_ = []

        left = jup_idx
        right = n-1
        while left<right:
            residual = tar_num - nums[left]
            if residual == nums[right]:
                ans_.append([residual,nums[left]])
                left+=1

            elif nums[right]>residual: 
                right-=1 

            elif nums[right]<residual: 
                left+=1 

        
        # for i in range(jup_idx, n):
        #     # if i == jup_idx: continue

        #     residual = tar_num - nums[i]
        #     if residual in dit_:
        #         ans_.append([residual,nums[i]])
        #     dit_[nums[i]] = i

        return ans_



