# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        def max_depth_recursively(node):
            if node is None:
                return 0
            left_depth = max_depth_recursively(node.left) + 1
            right_depth = max_depth_recursively(node.right) + 1
            return max(left_depth,right_depth)
        
        return max_depth_recursively(root)

        