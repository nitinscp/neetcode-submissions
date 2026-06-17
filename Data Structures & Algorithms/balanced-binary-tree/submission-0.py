# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def is_tree_balanced(node):
            if node is None:
                return (0,True)
            else:
                left_status = is_tree_balanced(node.left)
                right_status = is_tree_balanced(node.right)

                if left_status[1] == False or right_status[1] == False:
                    return (-1, False)
                
                tree_status = abs(left_status[0] - right_status[0]) < 2
                return (max(left_status[0], right_status[0]) +1, tree_status)
        return is_tree_balanced(root)[1]

        