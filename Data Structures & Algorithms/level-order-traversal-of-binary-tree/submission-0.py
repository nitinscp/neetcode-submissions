# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        level_traversal = []
        queue = deque()
        
        if not root:
            return level_traversal
            
        queue.append(root)
        
        while queue:
            
            total_len = len(queue)
            node_list = []
            for _ in range(total_len):
                node = queue.popleft()
                node_list.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            level_traversal.append(node_list)
        return level_traversal

        