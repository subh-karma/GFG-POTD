class Solution:
    def minDecreasingSub(self, arr):
        # code here
        from bisect import bisect_right

        q = []
        for e in arr:
            k = bisect_right(q, e)
            if k == len(q):
                q.append(e)
            else:
                q[k] = e
        return len(q)

        
