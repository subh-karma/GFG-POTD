class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        q=[u]
        seen=set()
        cnt=0
        while q:
            nq=[]
            for cur in q:
                if cur in seen:
                    continue
                seen.add(cur)
                if cur==v:
                    return cnt
                for nxt in adj[cur]:
                    nq.append(nxt)
            q=nq
            cnt+=1
        return -1
        # code here
