# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        paths = []

        def dfs(node, remaining_sum, cur_path):
            if not node:
                return

            remaining_sum -= node.val
            cur_path.append(node.val)

            if not node.left and not node.right and remaining_sum == 0:
                paths.append(cur_path[:])

            dfs(node.left, remaining_sum, cur_path)
            dfs(node.right, remaining_sum, cur_path)

            cur_path.pop()

        dfs(root, targetSum, [])
        return paths