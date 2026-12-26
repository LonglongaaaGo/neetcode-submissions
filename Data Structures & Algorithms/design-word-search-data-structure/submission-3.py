class WordDictionary:

    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        curr = self.root

        for s in word:
            if s not in curr:
                curr[s] = {}
            curr = curr[s]
        curr["#"] = True
        

    def search(self, word: str) -> bool:
        return self.dfs(0,word,self.root)

    def dfs(self,idx,word,curr):
        
        for i in range(idx,len(word)):
            vacal = word[i]

            if vacal == '.':
                for key in curr:
                    if key == "#": continue
                    if self.dfs(i+1,word,curr[key]): return True
                return False
            else:
                if vacal not in curr:
                    return False
                curr = curr[vacal]
        if "#" in curr: return True
        return False


