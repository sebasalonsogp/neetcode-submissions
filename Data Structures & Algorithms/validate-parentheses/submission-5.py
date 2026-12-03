class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = {')':'(',']':'[' ,'}':'{' }


        for c in s:
            if stack and c in closeToOpen:
                if closeToOpen[c] != stack[-1]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        

        return not stack 