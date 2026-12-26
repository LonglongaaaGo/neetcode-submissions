class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        def expand_center(left,right,s):
            count = 0
            while left>=0 and right<n and s[left] == s[right]:
                left-=1
                right+=1
                count+=1
            return count

        final_out = 0
        for i in range(n):

            count = expand_center(i,i,s)
            final_out+=count
            
            count = expand_center(i,i+1,s)
            final_out+=count
        return final_out


                
