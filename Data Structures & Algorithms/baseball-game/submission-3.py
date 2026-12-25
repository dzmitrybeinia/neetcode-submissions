class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for op in operations:
            if op == "+":
                prev = int(stack.pop())
                next = int(stack[-1]) + prev
                stack.append(prev)
                stack.append(next)
            elif op == "D":
                top = int(stack[-1])
                stack.append(2*top)
            elif op == "C":
                stack.pop()
            else:
                stack.append(int(op))
        sum = 0
        while stack:
            sum += stack.pop()
        return sum