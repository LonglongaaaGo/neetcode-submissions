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
                # id_ = "".join(str(a))
                # if id_ in set_: continue
                # set_.add(id_)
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
            current_sum = nums[left] + nums[right]
            if current_sum ==  tar_num:
                ans_.append([-tar_num,nums[left],nums[right]])

                left_num,right_num = nums[left],nums[right]

                left+=1
                right-=1

                while left<right and nums[left] == left_num:
                    left+=1
                while left<right and nums[right] == right_num:
                    right-=1        

            elif current_sum>tar_num: 
                right-=1 

            elif current_sum<tar_num: 
                left+=1 

        return ans_



