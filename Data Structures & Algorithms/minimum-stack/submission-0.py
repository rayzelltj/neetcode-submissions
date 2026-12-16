class MinStack:

    def __init__(self):
        self.stack = [] # (value, current_min)
        

    def push(self, val: int) -> None:
        temp_min = val
        if self.stack:
            value, current_min = self.stack[-1]
            if current_min < temp_min:
                temp_min = current_min
        self.stack.append((val, temp_min))
        

    def pop(self) -> None:
        self.stack.pop()
        

    def top(self) -> int:
        value, current_min = self.stack[-1]
        return value

    def getMin(self) -> int:
        value, current_min = self.stack[-1]
        return current_min
