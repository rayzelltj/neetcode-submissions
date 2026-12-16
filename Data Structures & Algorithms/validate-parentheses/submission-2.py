class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {")":"(", "}":"{", "]":"["} 
        stack = []

        for char in s:
            if char in closeToOpen:
                if len(stack)>0 and closeToOpen[char] == stack.pop():
                    continue
                else:
                    return False
            else: 
                stack.append(char)
        
        if not stack:
            return True
        else:
            return False

        
        