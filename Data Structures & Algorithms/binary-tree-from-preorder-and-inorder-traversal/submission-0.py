# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx_map = { val : idx for idx, val in enumerate(inorder)}
        self.idx = 0

        def dfs(l, r):
            if l >= r:
                return None

            node_val = preorder[self.idx]
            mid = idx_map[node_val]

            self.idx += 1

            root = TreeNode(node_val)

            root.left = dfs(l, mid)
            root.right = dfs(mid + 1, r)

            return root

        return dfs(0, len(preorder))