class Solution:
	def isCycle(self, adj: list[list[int]]) -> bool:
         n = len(adj)
         visited = [False] * n
         for u in range(n):
             if visited[u]:
                 continue
             s = [(u, u)]
             visited[u] = True
             while s:
                 v, parent_v = s.pop()
                 for w in adj[v]:
                     if w == parent_v:
                         continue
                     if visited[w]:
                         return True
                     visited[w] = True
                     s.append((w, v))
         return False
		# Code here
		
