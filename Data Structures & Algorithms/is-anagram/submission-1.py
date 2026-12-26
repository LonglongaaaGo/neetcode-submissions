class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        

        dict_ = {}

        for i in list(s):
            if i in dict_.keys():
                dict_[i] += 1
            else:
                dict_[i] = 1

        for j in list(t):
            
            if j not in dict_.keys(): return False

            dict_[j]-=1

            if dict_[j] <0: return False

        for k in dict_.keys():
            if dict_[k] != 0: return False


        return True

        