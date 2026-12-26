


class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        graph = {c:set() for word in words for c in word}

        for i in range(len(words)-1):
            w1,w2 = words[i],words[i+1]
            min_len = min(len(w1),len(w2))
            
            if w1[:min_len] == w2[:min_len] and len(w1)>len(w2):return ""

            for i in range(min_len):
                if w1[i] != w2[i]: 
                    graph[w1[i]].add(w2[i])
                    break
            
        visit = {}
        out_list = []
        def dfs(node):
            if node in visit and visit[node] == 1: return False
            if node in visit and visit[node] == 2: return True

            visit[node] = 1
            nodes = graph[node]
            for node_ in nodes:
                if not dfs(node_): return False

            visit[node] = 2
            out_list.append(node)

            return True 

        for c in graph:
            if not dfs(c): return ""
        out_list.reverse()
        return "".join(out_list)  

        



            
        
        
        
            

        