class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        
        graph = defaultdict(list)

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = set()
        component_count = 0
        for node in range(n):
            #print(f"Node is {node}")
            if node not in visited:
                component_count += 1
                self._dfs(node, graph, visited)
        

        return component_count

    def _dfs(self, node: int, graph: list[list[int]], visited: set) -> None:
        visited.add(node)
        
        for neighbhour in graph[node]:
            if neighbhour not in visited:
                self._dfs(neighbhour, graph, visited)





        