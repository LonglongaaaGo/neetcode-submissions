class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        dict_ = {}

        for i in s:
            dict_[i] = dict_.get(i,0) +1

        for j in t:
            if j not in dict_ or dict_[j] == 0: return False

            dict_[j]-=1

          

        for k in dict_.keys():
            if dict_[k] != 0: return False


        return True

        