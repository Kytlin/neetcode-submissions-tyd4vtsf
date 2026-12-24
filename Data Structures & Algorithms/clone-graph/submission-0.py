"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        oldToNew = {}

        def dfs(cur_node):
            if cur_node in oldToNew:
                return oldToNew[cur_node]

            new_node = Node(cur_node.val)
            oldToNew[cur_node] = new_node

            for next_node in cur_node.neighbors:
                new_node.neighbors.append(dfs(next_node))

            return new_node

        return dfs(node)