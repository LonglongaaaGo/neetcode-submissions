class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        
        dict_ = {}
        for i,str_ in enumerate(strs):

            hash_ = self.str_hash(str_)
            list_ = dict_.get(hash_,[])
            list_.append(str_)
            dict_[hash_]= list_

        out_ = []

        for i in dict_.keys():
            out_.append(dict_[i])

        return out_
    
    def str_hash(self,str_):
        
        arry = [0]*26
        for i in str_:
            idx= ord(i) - ord('a')
            arry[idx] += 1
        
        res = "#".join(map(str,arry))
        return res
    
    

        