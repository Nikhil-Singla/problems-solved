class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        seen = set( edges[0] )
        for i in edges[1]:
            if i in seen: return i

        return None
