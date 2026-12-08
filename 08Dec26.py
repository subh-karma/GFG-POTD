
import heapq

class Solution:
    def primMST(self, adj):

        V = len(adj)

        visited = [False] * V

        # Min heap: (weight, vertex)
        pq = [(0, 0)]

        mst_sum = 0

        while pq:

            weight, u = heapq.heappop(pq)

            if visited[u]:
                continue

            visited[u] = True
            mst_sum += weight

            # Traverse adjacent vertices
            for v, w in adj[u]:

                if not visited[v]:
                    heapq.heappush(pq, (w, v))

        return mst_sum
