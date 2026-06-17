class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if len(edges) != n -1:
            return False

        adj_list = defaultdict(list)
        
        for u, v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        visited = set()

        stack = [0]
        visited.add(0)

        while stack:
            node = stack.pop()

            for neighbor in adj_list[node]:
                if neighbor not in visited:
                    stack.append(neighbor)
                    visited.add(neighbor)


        return len(visited) == n
        


        