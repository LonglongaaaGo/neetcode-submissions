from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        if beginWord == endWord: return 0
        if endWord not in wordList: return 0

        def one_word(word1,word2):
            if len(word1) != len(word2): return False

            diff_count = 0
            for a,b in zip(word1,word2):
                if a!=b: diff_count +=1
                if diff_count>1:return False

            return True if diff_count==1 else False

        def possible_word(word):
            
            for i in range(len(word)):
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    if word[i] == c: continue
                    n_word = word[:i] + c + word[i+1:]




                



        visited = set()
        def bfs(beginWord,endWord):
            que = deque()
            que.append((beginWord,1))

            while que:
                word,step = que.popleft()

                if len(wordList)> 260:
                    for i in range(len(word)):
                        for c in 'abcdefghijklmnopqrstuvwxyz':
                            if word[i] == c: continue
                            n_word = word[:i] + c + word[i+1:]

                            if n_word not in visited:
                                vsited.add(n_word)
                                if n_word == endWord: 
                                    return step+1
                                que.append((n_word,step+1))
                else:
                    for i,n_word in enumerate(wordList):

                        if n_word not in visited and one_word(n_word,word):
                            visited.add(n_word)

                            if n_word == endWord: 
                                return step+1
                            que.append((n_word,step+1))

            return 0

        count = bfs(beginWord,endWord)
        return count

        

                    


                
