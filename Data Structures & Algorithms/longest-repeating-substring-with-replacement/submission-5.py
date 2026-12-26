class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        if n<=1: return n

        left = 0
        right = 1

        max_freq = 1
        dic = {s[left]:1}
        max_len = 1
        window = 1
        while left < right and right < n:

            dic[s[right]] = dic.get(s[right],0)+1
            window+=1
            max_freq = max(max_freq,dic[s[right]])

            while max_freq + k < window:
                dic[s[left]]-=1
                left+=1
                window-=1

            right+=1
            max_len = max(max_len,right - left)    
            
        return max_len
            


            





        