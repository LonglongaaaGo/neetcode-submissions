
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        if not board or not board[0]: return []

        root = TrieNode()
        for word in words:
            curr = root
            for s in word:
                if s not in curr.children:
                    curr.children[s] = TrieNode()
                curr = curr.children[s]
            curr.word = word

        ans = set()
        def dfs(x,y,node):
            char_ = board[x][y]

            if char_ not in node.children: return
            
            next_node = node.children[char_]
            if next_node.word:
                ans.add(next_node.word)

            board[x][y] = "#"
            steps = [(-1,0),(0,-1),(1,0),(0,1)]

            for step in steps:
                x_,y_ = step
                fin_x,fin_y = x+x_,y+y_
                if fin_x<0 or fin_x>=len(board) or fin_y<0 or fin_y>=len(board[0]): continue 
                if board[fin_x][fin_y] == "#": continue
                dfs(fin_x,fin_y,next_node)
            
            board[x][y] = char_


        for x in range(len(board)):
            for y in range(len(board[0])):
                dfs(x,y,root)

        return list(ans)
    
   








            


        