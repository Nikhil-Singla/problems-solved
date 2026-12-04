class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        start = 0
        last = len(s)-1

        if len(s) == 1:
            return 0

        while(start <= last):
            if s[start] == s[last]:
                return start
            else:
                start += 1
                last -= 1

        return -1
