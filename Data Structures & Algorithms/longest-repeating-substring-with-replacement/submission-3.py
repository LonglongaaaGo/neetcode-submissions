class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        n = len(s)
        if n <= 1: return n

        left = 0
        right = 1

        dict_ = {s[left]:1}
        max_id = s[left]
        max_req = 1

        win_size = 1
        max_len = 1
        while left < right and right < n:
            
            dict_[s[right]] = dict_.get(s[right],0) + 1
            win_size+=1

            max_req = max(max_req,dict_[s[right]])
            # if dict_[s[right]] > dict_[max_id]:
            #     max_id = s[right]

            while max_req + k < win_size:
                dict_[s[left]]-= 1
        
                win_size -= 1
                left += 1


            right+=1
            max_len = max(max_len,right-left)

        return max_len

            
            


            





        