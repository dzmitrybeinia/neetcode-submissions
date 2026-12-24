class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token == "+":
                stack.append(int(stack.pop()) + int(stack.pop()))
            elif token == "*":
                stack.append(int(stack.pop()) * int(stack.pop()))
            elif token == "-":
                prev = int(stack.pop())
                prev_prev = int(stack.pop())
                stack.append(prev_prev - prev)
            elif token == "/":
                prev = int(stack.pop())
                prev_prev = int(stack.pop())
                stack.append(prev_prev / prev)
            else:
                stack.append(token)
        return int(stack.pop())
            
