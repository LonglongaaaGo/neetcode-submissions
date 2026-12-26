# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        self.pre = None
        ans = self.traverse(root)
    
        return ans

    
    def traverse(self,root):
        if not root: return True

        ans = self.traverse(root.left)
        if not ans: return False

        if self.pre is not None and self.pre >= root.val:
            return False
        
        self.pre = root.val
    
        return self.traverse(root.right)


        


        