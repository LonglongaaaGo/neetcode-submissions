# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        
        self.list_ = []
        self.dfs(root,self.list_)
        
        return ",".join(self.list_)

    def dfs(self,root,list_):

        if not root: 
            list_.append("N")
            return
        
        list_.append(str(root.val))
        self.dfs(root.left,list_)
        self.dfs(root.right,list_)


    def traverse(self,list_):
        if list_ == []: return None
        if len(list_) == 0: return None
        if self.idx>= len(list_): return None


        if list_[self.idx] == "N":
            self.idx+=1
            return None

        root = TreeNode(int(list_[self.idx]))
        self.idx+=1
        root.left = self.traverse(list_)
        root.right = self.traverse(list_)

        return root

            



    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        
        list_ = data.split(",")
        self.idx = 0

        root = self.traverse(list_)

        return root






