# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root: return True

        out_list = []
        self.traverse(root,out_list)
        if len(out_list) == 1: return True

        pre = out_list[0]
        for i in range(1,len(out_list)):
            if out_list[i]<=pre: return False
            pre = out_list[i]

        return True

    
    def traverse(self,root,list_):
        if not root: return

        self.traverse(root.left,list_)

        list_.append(root.val)
        
        self.traverse(root.right,list_)

        return


        


        