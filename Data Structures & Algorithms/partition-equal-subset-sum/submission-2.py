class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        n = len(nums)
        sum_ = 0
        for i in range(n):
            sum_+=nums[i] 
        if sum_%2 != 0: return False
        
        note = [0]*n

        mem = { i:{} for i in range(n)}
        def get_sub(idx,num):
            if idx >= n: return False
            if num < 0: return False
            if num == 0:return True
            
            
            if num in mem[idx]:
                return mem[idx][num]

            ans = False
            for i in range(idx,n):
                if note[i]: continue
                note[i] = 1
                ans = get_sub(i+1,num - nums[i])
                if ans == True:
                    return ans
                note[i] = 0
            mem[idx][num] = ans
            return mem[idx][num]

        ans = get_sub(0,sum_//2)

        return ans      
            

