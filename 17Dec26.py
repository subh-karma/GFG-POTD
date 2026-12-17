class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
           parent = list(range(V))
           rank = [0] * V

           def find(u: int):
               if parent[u] != u:
                   parent[u] = find(parent[u])
               return parent[u]

           def union(u: int, v: int) -> bool:
               u, v = find(u), find(v)
               if u == v:
                   return False
               ru, rv = rank[u], rank[v]
               if ru >= rv:
                   parent[v] = u
                   if ru == rv:
                       rank[u] += 1
               else:
                   parent[u] = v
               return True

           for u, v in edges:
               if not union(u, v):
                   return False
           root = find(parent[0])
           return all(find(p) == root for p in parent)
        # code here
        
