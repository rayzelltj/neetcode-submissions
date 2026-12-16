import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if t == "+":
                stack.append(int(stack.pop()+stack.pop()))
            elif t == '-':
                r = stack.pop()
                l = stack.pop()
                stack.append(int(l-r))
            elif t == '*':
                stack.append(stack.pop() * stack.pop())
            elif t == '/':
                r = stack.pop()
                l = stack.pop()
                stack.append(int(l/r))
            else:
                stack.append(int(t))
        return stack[0]

