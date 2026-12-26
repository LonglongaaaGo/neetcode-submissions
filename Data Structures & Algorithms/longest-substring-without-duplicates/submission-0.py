class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #
        n = len(s)
        if n<=1: return n
        #
        left = 0
        right = 1
        
        window = {s[left]: 1}

        max_len = 1
        len_ = 1
        while left < right and right<n:
            window[s[right]] = window.get(s[right],0) +1
            len_+=1

            while window[s[right]]>1:
                window[s[left]] =  window.get(s[left],0) - 1
                left+=1
                len_-=1

            right+=1
            max_len = max(len_,max_len)

        return max_len            
    

        