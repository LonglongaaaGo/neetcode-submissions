class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        def expand_center(left,right):
            while left>=0 and right<n and s[left] == s[right]:
                left-=1
                right+=1
            
            return left+1,right-1

        start,end = 0,0
        for i in range(n):
            if (n-i)*2 < (end+1 - start): continue
            le,ri = expand_center(i,i)
            if ri-le > end-start:
                end = ri
                start = le
            
            le,ri = expand_center(i,i+1)
            if ri-le > end-start:
                end = ri
                start = le

        return s[start:end+1]


    





