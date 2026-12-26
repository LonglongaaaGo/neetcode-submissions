# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        self.gl_max = -float('inf')
        self.dfs(root)

        return self.gl_max


    def dfs(self,root):
        if not root: return 0

        left_gain = max(0,self.dfs(root.left))
        right_gain = max(0,self.dfs(root.right))

        val = root.val + left_gain + right_gain

        connect_val = root.val +  left_gain + right_gain

        self.gl_max = max(self.gl_max,connect_val)

        return root.val + max(left_gain,right_gain)


