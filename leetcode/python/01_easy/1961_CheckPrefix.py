class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        count = 0
        n = len(s)
        for i in words:
            for j in i:
                if count == n:
                    return False
            
                elif s[count] == j:
                    count += 1
            
                else:
                    return False

            if count == n:
                    return True

        return False
