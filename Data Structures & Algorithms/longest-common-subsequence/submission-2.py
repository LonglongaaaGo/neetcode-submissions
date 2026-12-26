class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        m = len(text1)
        n = len(text2)

        notes = [ [-1]*n for i in range(m) ]
        def dp(x,y):
            if x <0 or y<0: return 0
            if notes[x][y] != -1: return notes[x][y]

            if text1[x] == text2[y]:
                ans = 1 + dp(x-1,y-1) 
            else:
                left = dp(x-1,y)
                right = dp(x,y-1)
                ans = max(left,right)

            notes[x][y] = ans

            return notes[x][y]
                
        ans = dp(m-1,n-1)

        return ans





