class PrefixTree:

    def __init__(self):
        
        self.root = {}


    def insert(self, word: str) -> None:
        curr = self.root
        for s in word:
            if s not in curr:
                curr[s] = {}
            curr = curr[s]
        curr["#"] = True

    def search(self, word: str) -> bool:
        curr = self.root
        for s in word:
            if s not in curr:
                return False
            curr = curr[s]
        if "#" in curr and curr["#"] == True: return True
        return False

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for s in prefix:
            if s not in curr:
                return False
            curr = curr[s]
        return True


        