class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows = len(land)
        cols = len(land[0])

        counted = set()
        ret = []

        for i in range(rows):
            for j in range(cols):
                if(
                    (land[i][j] == 1) and    # Its a farm
                    (i == 0 or land[i-1][j] == 0) and   # Its either top of the row, or lies in the top of the rect
                    (j == 0 or land[i][j-1] == 0)       # It also is either leftmost, or lies in the left of the rect
                ):
                    topleft = [i, j]
                    bottomright = [i, j]
                    for tmp in range(i+1, rows):
                        if land[tmp][j] == 0:
                            break
                        bottomright[0] += 1

                    for tmp in range(j+1, cols):
                        if land[i][tmp] == 0:
                            break
                        bottomright[1] += 1

                    ret.append(topleft + bottomright)

        return ret
