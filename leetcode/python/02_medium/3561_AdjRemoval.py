class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for i in s:
            stack.append(i)
            while len(stack) > 1:
                if abs(ord(stack[-1]) - ord(stack[-2]))%24 == 1:
                    stack.pop()
                    stack.pop()
                else:
                    break

        return "".join(stack)
