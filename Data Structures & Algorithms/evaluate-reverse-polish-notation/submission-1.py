class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        for token in tokens:

            if token in ["+","-","*","/"]:

                right = int(stack.pop())
                left  = int(stack.pop())

                if token == "+":
                    ans = left + right
                elif token == "-":
                    ans = left - right
                elif token == "*":
                    ans = left * right
                elif token == "/":
                    ans = left / right
                stack.append(ans)
            else:
                stack.append(token)

        return int(stack[0])


