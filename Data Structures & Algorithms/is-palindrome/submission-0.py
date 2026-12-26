import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        str_ = re.sub(r'[^a-z0-9]','',s.lower())

        left = 0
        right = len(str_) -1 

        while left<=right:
            if str_[left] == str_[right]:
                left+=1
                right-=1
            else:
                return False

        return True







