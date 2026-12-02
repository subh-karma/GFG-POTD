class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
            n = len(adj)
            parts = [-1] * n
            for u in range(n):
                if parts[u] != -1:
                    continue
                s = [u]
                parts[u] = 0
                while s:
                    u = s.pop()
                    other = 1 - parts[u]
                    for v in adj[u]:
                        if parts[v] == -1:
                            parts[v] = other
                            s.append(v)
                        elif parts[v] == parts[u]:
                            return False
            return True
        # code here
        
