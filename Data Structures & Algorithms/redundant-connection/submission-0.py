class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = UnionFind(len(edges)+1)
        for edge in edges:
            u = edge[0]
            v = edge[1]
            if not uf.union(u,v):
                return [u,v]
        return []
class UnionFind:
    def __init__(self, n:int):
        self.n = n
        self.parent = list(range(n))
        self.size = [1]*n
        self.component_count = n
    def find(self, node:int):
        if self.parent[node] == node:
            return node
        self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, node_x: int, node_y: int)-> bool:
        root_node_x = self.find(node_x)
        root_node_y = self.find(node_y)

        if root_node_x != root_node_y:
            size_root_x = self.size[root_node_x]
            size_root_y = self.size[root_node_y]

            if size_root_x < size_root_y:
                root_node_x, root_node_y = root_node_y, root_node_x

            self.parent[root_node_y] = root_node_x
            self.size[root_node_x] += self.size[root_node_y]
            self.component_count -= 1
            return True
        return False

        