class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0: return False

        stack  = []

        for char in (s):
            if self.left(char):
                stack.append(char)
            else:
                if len(stack) ==0: return False
                left_char = stack[-1]
                stack.pop(-1)
                if not self.check(left_char,char): return False
        


        return True if len(stack)==0 else False


                
    def left(self,char):

        if char == "[" or char == "(" or char == "{": return True
        return False

    def check(self,left,right):
        if left == "[" and right == "]": return True
        if left == "(" and right == ")": return True
        if left == "{" and right == "}": return True
        return False



