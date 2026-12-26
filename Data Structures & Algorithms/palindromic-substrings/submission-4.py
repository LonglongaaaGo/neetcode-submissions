class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        count = 0

        note = [[-1] * n for _ in range(n)]

        def dp(i,j,s):
            if i>j: return False
            if note[i][j]!= -1: return note[i][j]
            if s[i] == s[j] and i == j: 
                note[i][j] = True
                return True
            if s[i] == s[j] and i+1 == j: 
                note[i][j] = True
                return True
            if s[i] == s[j] and dp(i+1,j-1,s) == True: 
                note[i][j] = True
                return True
            note[i][j] = False

            return note[i][j]

        
        
        count = 0
        for i in range(n):
            for j in range(i,n):
                if dp(i,j,s):
                    count+=1

        return count
                
