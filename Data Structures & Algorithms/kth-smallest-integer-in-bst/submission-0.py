# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k = k
        self.ans = 0
        def inorder(root):
            
            if root is not None:
                inorder(root.left)
                self.k = self.k - 1
                print(f"Node {root.val} and k: {self.k}")
                if self.k == 0:
                    print(f"here and node is {root.val}")
                    self.ans =  root.val
                    return 
                inorder(root.right)

        inorder(root)
        return self.ans
