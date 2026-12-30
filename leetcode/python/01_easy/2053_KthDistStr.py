class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        seen = Counter(arr)
        passed = set([k for k, v in seen.items() if v == 1])
        if len(passed) < k:
            return ""

        for i in arr:
            if i in passed:
                if k == 1:
                    return i
                else:
                    k -= 1
        
        return ""
