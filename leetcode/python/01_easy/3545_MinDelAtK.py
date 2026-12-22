class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        if len(count) <= k:
            return 0
        else:
            removal = len(count) - k

        arrs = list(count.most_common())
        return sum( value for key, value in arrs[-removal:] )
