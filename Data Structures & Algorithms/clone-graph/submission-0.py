"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return node
        original_to_clone_map = {}
        newNode = Node(node.val)
        original_to_clone_map[node] = newNode
        self.dfs(node, original_to_clone_map)
        return newNode
    def dfs(self, node: Optional['Node'], original_to_clone_map: Dict[Optional['Node'], Optional['Node']]):
        
        for adj_node in node.neighbors:
            if adj_node not in original_to_clone_map:
                newCloneNode= Node(adj_node .val)
                original_to_clone_map[adj_node] = newCloneNode
                original_to_clone_map[node].neighbors.append(newCloneNode)
                self.dfs(adj_node , original_to_clone_map)
            else :
                original_to_clone_map[node].neighbors.append(original_to_clone_map[adj_node])
            

        