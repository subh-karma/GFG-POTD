class Solution:
    def countEdges(self, adj: list[list[int]]) -> int:
        res = 0
        for vec in adj:
            res += len(vec)
        return res // 2
