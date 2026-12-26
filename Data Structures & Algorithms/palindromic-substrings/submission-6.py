class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        note = [[-1] * n for _ in range(n)]

        count = 0
        for i in range(n-1,-1,-1):
            for j in range(i,n):
                if s[i] == s[j] and i == j:
                    note[i][j] = True
                    count+=1
                elif s[i] == s[j] and i+1 == j:
                    note[i][j] = True
                    count+=1
                elif s[i] == s[j] and note[i+1][j-1]:
                    note[i][j] = True
                    count+=1
                else:
                    note[i][j] = False

        return count

                
