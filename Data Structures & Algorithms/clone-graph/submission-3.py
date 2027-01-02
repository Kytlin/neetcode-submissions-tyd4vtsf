"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited = {}

        def dfs(cur_node):
            if not node:
                return None

            if cur_node in visited:
                return visited[cur_node]

            new_node = Node(cur_node.val)
            visited[cur_node] = new_node

            for adj_node in cur_node.neighbors:
                new_node.neighbors.append(dfs(adj_node))

            return new_node

        return dfs(node)