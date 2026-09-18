class Solution:
    def isValid(self, s: str) -> bool:
        # define a map for close to Open
        # As we iterate, add left brackets to stack
        # If we happen to see a closing bracket, check to see that our top of stack is a match
        # If it is pop and continue
        # Otherwise we return fales


        stack=  []
        closeToOpen = {'}':'{',')':'(',']':'['}

        for c in s:
            if c in closeToOpen: # If it is a left bracket
                if stack and closeToOpen[c]==stack[-1]: # Check to see that it matches
                    stack.pop() 
                else: # if it doesnt match or we just dont have a left bracket return false
                    return False
            else: # Otherwise we have a left bracket
                stack.append(c)
        

        return not stack
           
        