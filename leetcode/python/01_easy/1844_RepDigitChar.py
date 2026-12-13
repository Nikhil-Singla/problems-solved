class Solution:
    def replaceDigits(self, s: str) -> str:
        
        def shift(char, num):
            return chr(ord(char)+int(num))

        ret = []
        for i in range(len(s)):
            if i % 2 != 0:
                ret.append( shift(s[i-1], s[i]) )
            else:
                ret.append(s[i])

        return "".join(ret)
