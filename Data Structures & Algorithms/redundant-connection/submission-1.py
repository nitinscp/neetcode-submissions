from collections import defaultdict
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        self.graph = defaultdict(list)

        for edge in edges:
            u = edge[0]
            v = edge[1]
            if u in self.graph and v in self.graph and self.dfs(u,v, set()):
                return [u,v]
            self.graph[u].append(v)
            self.graph[v].append(u)
        return []

    def dfs(self, start_node, end_node, visited)->bool:

        if start_node == end_node:
            return True
        visited.add(start_node)

        for neighbor in self.graph[start_node]:
            if neighbor not in visited:
                if  self.dfs(neighbor, end_node, visited):
                    return True
        return False
        
