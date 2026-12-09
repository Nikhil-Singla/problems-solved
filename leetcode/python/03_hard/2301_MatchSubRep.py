class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m = len(sub)
        n = len(s)

        table = defaultdict(set)
        for i, j in mappings:
            table[i].add(j)

        for i in range(n-m+1):
            curr = s[i:i+m]
            cnt = 0
            for j, k in zip(curr, sub):
                if j == k or (j in table[k]):
                    cnt += 1
                else:
                    break

            if cnt == m:
                return True
        
        return False
