# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []
        
        que = deque()
        que.append(root)

        fin_list = []
        while que:
            size_ = len(que)
            level_list = []
            
            for i in range(size_):
                head = que.popleft()
                level_list.append(head.val)

                if head.left: que.append(head.left)
                if head.right: que.append(head.right)
            
            fin_list.append(level_list)
        
        return fin_list






