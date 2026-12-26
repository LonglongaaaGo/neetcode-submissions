"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return None
        node_map = {}

        def dfs(node):
            if node in node_map:
                return node_map[node]

            new_ = Node(node.val)
            node_map[node] = new_

            for node_ in node.neighbors:
                if node_ in node_map:
                    new_.neighbors.append(node_map[node_])          
                else:
                    new_.neighbors.append(dfs(node_))
            return new_

        def bfs(root):

            que = deque()
            que.append(root)

            node_map = {}
            node_map[root] = Node(val = root.val)

            while que:

                node = que.popleft()
                tar_node = node_map[node]
                for node_ in node.neighbors:
                    if node_ in node_map:
                        tar_node.neighbors.append(node_map[node_])
                    else:
                        new_ = Node(val=node_.val)
                        node_map[node_] = new_
                        tar_node.neighbors.append(new_)
                        que.append(node_)

            return node_map[root]
        # return dfs(root)

        return bfs(node)


       

