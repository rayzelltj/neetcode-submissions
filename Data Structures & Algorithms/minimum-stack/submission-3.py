class MinStack:

    def __init__(self):
        self.stack = [] #space complexity: O(n)
        self.minStack = [] #keeps track of min, space: O(n)

    def push(self, val: int) -> None:
        if not self.stack:
            self.minStack.append(val)
        else:
            if val < self.minStack[-1]:
                self.minStack.append(val)
            else: 
                self.minStack.append(self.minStack[-1])
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int: #time complexity: O(1)
        return self.minStack[-1]
