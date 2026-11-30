class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        from collections import defaultdict
        edg=defaultdict(set)
        for ix,arr in enumerate(adj):
            for nxt in arr:
                edg[nxt].add(ix)
        from functools import cache
        @cache
        def dp(cur=v):
            nonlocal edg,u
            if cur==u:
                return 1
            ret=0
            for prv in edg[cur]:
                ret+=dp(prv)
                ret%=10**9+7
            return ret
        return dp()
        # code here
