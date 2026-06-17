class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #Build Graph
        adj_list = defaultdict(list)
        
        for u, v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        visited = set()
        num_component = 0
        for node in range(n):
            if node not in visited:
                num_component += 1
                self.dfs(node, adj_list, visited)
        return num_component
    def dfs(self, node: int, adj_list: Dict[int,List[int]], visited:Set):
        visited.add(node)
        for neighbor in adj_list[node]:
            if neighbor not in visited:
                self.dfs(neighbor, adj_list, visited)

        