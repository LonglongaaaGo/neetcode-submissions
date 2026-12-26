class Solution:
    def numDecodings(self, s: str) -> int:
        
        mapping = []
        for i in range(1,27):
            mapping.append(str(i))

        note = [-1]*len(s)
        def dfs(idx,s):
            if idx>=len(s): return 0
            if note[idx]!= -1: return note[idx]
            if idx ==0: 
                if str(s[idx:idx+1]) in mapping:
                    note[idx] = 1
                    return 1
                return 0
            if idx ==1: 
                count = 0
                if str(s[idx-1:idx+1]) in mapping:
                    count+=1
                if str(s[idx:idx+1]) in mapping:
                    if dfs(idx-1,s)>0:
                        count +=1
                note[idx] = count
                return count
      
            count = 0
            if str(s[idx:idx+1]) in mapping:
                count += dfs(idx-1,s) 
            if str(s[idx-1:idx+1]) in mapping:
                count += dfs(idx-2,s)

            note[idx] = count
            return count
        
        return dfs(len(s)-1,s)





        