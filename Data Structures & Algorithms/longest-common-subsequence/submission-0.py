class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        dict_ = {}
        def prefix_tree(dict_,word):

            tree = dict_
            for w in word:
                if w not in tree:
                    tree[w] = {}
                tree = tree[w]
            tree["#"] = True
        
        prefix_tree(dict_,text1)
        prefix_tree(dict_,text2)

        m = len(text1)
        n = len(text2)

        notes = [ [-1]*n for i in range(m) ]
        def dp(x,y):
            if x <0 or y<0: return 0
            if x==0 and y == 0:
                if text1[x] == text2[y]: return 1
                else: return 0

            if notes[x][y] != -1: return notes[x][y]

            ans = dp(x-1,y-1) 
            if text1[x] == text2[y]:
                ans += 1 

            left = dp(x-1,y) 
            right = dp(x,y-1) 

            ans = max(ans,left,right)
            notes[x][y] = ans

            return notes[x][y]
                
        ans = dp(m-1,n-1)

        return ans





