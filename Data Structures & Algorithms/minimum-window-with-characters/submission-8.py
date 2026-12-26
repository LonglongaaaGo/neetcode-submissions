class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if s is None or t is None or len(s)<len(t): return ""
        t_set = {}
        for i in range(len(t)):
            t_set[t[i]] = t_set.get(t[i],0) + 1
          
        left = 0
        right = 0
        wind_ = {}
        min_len = float("inf")
        min_str = ""
        formed = 0
        while right<len(s):
            char = s[right]
            wind_[char] = wind_.get(char,0)+1
            if char in t_set.keys() and t_set[char]== wind_[char]:formed+=1

            right+=1
            
            while len(t_set.keys()) == formed:
                if right-left< min_len:
                    min_len = right-left
                    min_str = s[left:right]

                remove_chart = s[left]

                if  remove_chart in t_set.keys() and t_set[remove_chart]== wind_[remove_chart]:
                    formed-=1
                    
                wind_[remove_chart]-=1
                
                left+=1

        return min_str

    # def check(self,s_set,t_set):
    #     for key in t_set.keys():
    #         if key not in s_set.keys(): return False
    #         if t_set[key] > s_set[key]: return False

    #     return True
            

            
            





                
        
        
        

