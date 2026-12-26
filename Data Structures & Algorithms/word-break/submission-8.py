class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        if not s and not wordDict: return True
        if not s and wordDict: return False
        if s and not wordDict: return False

        dict_ = {}
        word_set = set()
        def insert_tree(dict_,word):
            tree = dict_
            for w in word:
                if w not in tree:
                    tree[w] = {}
                tree = tree[w]
            tree["#"] = True
            word_set.add(word)

        fail = set()
        n = len(s)
        def dfs(start):
            if start == n: return True
            if start in fail: return False

            tree = dict_
            for i in range(start, n):    # 2. 用 i 往后走，不破坏 start
                w = s[i]
                if w not in tree: break
                tree = tree[w]
                if "#" in tree:
                    if dfs(i+1):
                        return True
                
            fail.add(start)
            return False

        for word in wordDict:
            insert_tree(dict_,word)

        ans = dfs(0)

        return ans
            


        