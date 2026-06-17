# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        return self._is_valid_BST(root, float('-inf'), float('inf'))

    def _is_valid_BST(self, node: Optional[TreeNode], min_val:int, max_val:int)-> bool:
        
        if node is None:
            return True
        
        if not min_val < node.val < max_val:
            return False
        
        return self._is_valid_BST(node.left, min_val, node.val) and self._is_valid_BST(node.right,node.val, max_val)

        