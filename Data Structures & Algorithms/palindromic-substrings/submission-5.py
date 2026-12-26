class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        note = [[-1] * n for _ in range(n)]

        def dp(i: int, j: int) -> bool:
            if i > j:
                return False
            if note[i][j] != -1:
                return note[i][j]
            
            # 1. 单个字符一定是回文
            if i == j:
                note[i][j] = True
                return True
            
            # 2. 两个字符且相等，一定是回文
            if i + 1 == j and s[i] == s[j]:
                note[i][j] = True
                return True
            
            # 3. 长度大于2：首尾相等且内部 s[i+1..j-1] 是回文
            if s[i] == s[j] and dp(i + 1, j - 1):
                note[i][j] = True
                return True
            
            # 必须把 False 也缓存下来，避免重复计算
            note[i][j] = False
            return False

        count = 0
        for i in range(n):
            for j in range(i, n):
                if dp(i, j):
                    count += 1

        return count

                
