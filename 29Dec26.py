class Solution:
    def minSubsets(self, arr: list[int]) -> int:
            from collections import Counter
            return max(Counter(arr).values())
        # code here
        
