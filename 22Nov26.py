class Solution:
    def longestSubarrayDivK(self, arr, k):
        mx=sm=0
        prv={0:-1}
        for ix,ve in enumerate(arr):
            sm=(sm+ve)%k
            if sm in prv:
                mx=max(mx,ix-prv[sm])
            else:
                prv[sm]=ix
        return mx
		# code here
		
