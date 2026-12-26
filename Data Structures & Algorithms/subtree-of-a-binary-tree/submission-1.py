# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot: return True
        if not root: return False

        ans1 = self.isSame(root,subRoot)
        if ans1: return True

        ans2 = self.isSubtree(root.left,subRoot)
        ans3 = self.isSubtree(root.right,subRoot)

        return ans2 or ans3
    
    def isSame(self, left, right):

        if not left and not right: return True
        if not left and right: return False
        if left and not right: return False
        if left.val != right.val: return False

        le = self.isSame(left.left, right.left)
        re = self.isSame(left.right, right.right)

        return le and re



