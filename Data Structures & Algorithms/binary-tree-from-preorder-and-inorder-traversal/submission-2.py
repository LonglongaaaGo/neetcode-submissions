# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.mapping = {num:idx for idx,num in enumerate(inorder)}
        self.preorder = preorder
        self.inorder = inorder
        self.pre_idx = 0
        root = self.build(0,len(inorder))
        
        return root


    def build(self,left,right):
        if not preorder or not inorder: return None
         # 当前 inorder 区间 [left, right) 为空
        if left >= right:
            return None
            
        num = self.preorder[self.pre_idx]
        self.pre_idx+=1

        root = TreeNode(num)
        idx = self.mapping[num]
        left_size = idx

        left_tree = self.build(left,idx)
        right_tree = self.build(idx+1,right)

        root.left = left_tree
        root.right = right_tree

        return root
        





        