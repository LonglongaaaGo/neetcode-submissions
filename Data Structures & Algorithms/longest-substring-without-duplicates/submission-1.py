class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #
        n = len(s)
        if n<=1: return n
        #
        left = 0
        right = 1
        
        window = set(s[left])

        max_len = 1
        len_ = 1
        while left < right and right<n:
            
            while s[right] in window:
                window.remove(s[left])
                left+=1

            window.add(s[right])
            right+=1

            max_len = max(right - left,max_len)

        return max_len            
    

        