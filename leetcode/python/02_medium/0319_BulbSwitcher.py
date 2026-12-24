class Solution:
    def bulbSwitch(self, n: int) -> int:
        limit = int(math.sqrt(n))
        # We get factors, and even factors are off, while odd factors are on
        # Only perfect squares have odd factors, and hence will all say on.a
        return limit
