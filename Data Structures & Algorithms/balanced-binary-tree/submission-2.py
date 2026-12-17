# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                return (True, 0)

            left_balanced, left_height = dfs(node.left)
            right_balanced, right_height = dfs(node.right)

            is_balanced = True
            if not left_balanced or not right_balanced:
                is_balanced = False

            if abs(left_height - right_height) > 1:
                is_balanced = False

            return (is_balanced, 1 + max(left_height, right_height))

        return dfs(root)[0]