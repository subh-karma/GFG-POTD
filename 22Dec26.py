class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        # code here
        diff = [0] * n
        for interval in intervals:
            l, r, x = interval[0], interval[1], interval[2]

            diff[l] += x
            if r + 1 < n:
                diff[r + 1] -= x

        for i in range(1, n):
            diff[i] += diff[i - 1]

        return diff
        # code here
        
