class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0: return False

        map_ = {"}":"{",")":"(","]":"["}
        
        stack = []
        for char in s:
            if char in map_.keys():
                if len(stack) == 0: return False
                left_char = stack.pop()
                if map_[char] != left_char: return False
            else:
                stack.append(char)

        return len(stack) == 0
