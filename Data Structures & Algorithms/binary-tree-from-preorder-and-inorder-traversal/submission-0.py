# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        inorder_index_map = {val:index for index, val in enumerate(inorder)}

        self.preorder_index = 0
        
        def build_tree_recursively(left_boundary, right_boundary):
            if left_boundary > right_boundary :
                return None
            
            root_val = preorder[self.preorder_index]
            root = TreeNode(root_val)
            
            inorder_root_index = inorder_index_map[root_val]
            self.preorder_index += 1
            root.left 	= build_tree_recursively(left_boundary,inorder_root_index-1)
            root.right	= build_tree_recursively(inorder_root_index+1, right_boundary)
            return root
        return build_tree_recursively(0, len(preorder)-1)



        