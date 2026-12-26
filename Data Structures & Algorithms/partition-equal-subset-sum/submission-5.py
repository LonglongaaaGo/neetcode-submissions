class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        n = len(nums)
        sum_ = 0
        for i in range(n):
            sum_+=nums[i] 
        if sum_%2 != 0: return False
        
        # mem = { i:{} for i in range(n)}
        # def get_sub(idx,num):
        #     if num == 0:return True
        #     if idx >= n: return False
        #     if num < 0: return False
            
        #     if num in mem[idx]:
        #         return mem[idx][num]

        #     ans = False
        #     for i in range(idx,n):
        #         ans = get_sub(i+1,num - nums[i])
        #         if ans == True: break
        #     mem[idx][num] = ans
        #     return mem[idx][num]

        # ans = get_sub(0,sum_//2)

        mem = { i:{} for i in range(n)}
        def dfs(idx,num):
            if num == 0: return True
            if idx >= n: return False
            if num < 0: return False
            if num in mem[idx]: return mem[idx][num]

            ans1 = dfs(idx+1,num)
            ans2 = dfs(idx+1,num-nums[idx])
            mem[idx][num] = False
            if ans1 or ans2: 
                mem[idx][num] = True
                return mem[idx][num]
            return mem[idx][num]
        ans = dfs(0, sum_//2)
        return ans      
            

