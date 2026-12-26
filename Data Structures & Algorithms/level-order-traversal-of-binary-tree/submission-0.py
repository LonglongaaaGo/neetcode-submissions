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
        pre_count = 1
        count = 0
        list_ = []
        tmp = []
        while que:
            
            head = que.popleft()
            tmp.append(head.val)
            pre_count-=1
            

            if head.left: 
                que.append(head.left)
                count+=1
            if head.right: 
                que.append(head.right)
                count+=1

            if pre_count == 0:
                list_.append(tmp.copy())  
                pre_count = count
                count = 0
                tmp = []
              
        
        return list_

