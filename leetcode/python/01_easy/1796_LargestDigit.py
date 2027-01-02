class Solution:
    def secondHighest(self, s: str) -> int:
        counter = set()
        for i in s:
            try: counter.add(int(i))
            except Exception as e: pass

        flag = False
        for i in range(9, -1, -1):
            if i in counter:
                if flag is False:
                    flag = True
                else:
                    return i

        return -1
