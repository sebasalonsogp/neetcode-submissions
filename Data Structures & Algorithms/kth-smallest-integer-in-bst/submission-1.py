# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        curr = root
        stack = []
        while stack or curr:
            while curr: ## if we do curr.left, then leftmost node is not added 
                stack.append(curr)
                curr = curr.left
            # Now that we have gone as far left pop up
            curr = stack.pop()
            k-=1
            # Once we've popped, up check if we have found our target
            if k==0:
                return curr.val
            # Other wise try going right
    
            curr = curr.right
            # Now that we have gone right, try going left and repeat this.            
            