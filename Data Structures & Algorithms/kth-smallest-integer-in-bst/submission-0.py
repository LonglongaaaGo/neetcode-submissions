# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        list_ = []
        self.traverse( root,list_)

        return list_[k-1]

    def traverse(self, root,list_):
        if not root: return
    
        self.traverse(root.left,list_)
        list_.append(root.val)
        self.traverse(root.right,list_)

