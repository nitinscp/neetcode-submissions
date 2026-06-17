# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        queue = deque([root])
        rightmost_nodes = []
        while queue:
            
            level_size = len(queue)
            for i in range(level_size):
                current_node = queue.popleft()
                if i == (level_size-1):
                    rightmost_nodes.append(current_node.val)
                
                if current_node.left:
                    queue.append(current_node.left)
                if current_node.right:
                    queue.append(current_node.right)
        return rightmost_nodes

        