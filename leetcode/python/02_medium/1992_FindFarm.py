class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows = len(land)
        cols = len(land[0])

        counted = set()
        ret = []

        def count_rectangle(top_left, bottom_right):
            x1, y1 = top_left
            x2, y2 = bottom_right
            for i in range(x1, x2+1):
                for j in range(y1, y2+1):
                    counted.add((i, j))
            return None

        for i in range(rows):
            for j in range(cols):
                if (i,j) in counted:
                    continue
                
                elif land[i][j] == 1:
                    topleft = [i, j]
                    bottomright = [i, j]
                    for tmp in range(i+1, rows):
                        if land[tmp][j] == 0:
                            break
                        else:
                            bottomright[0] += 1

                    for tmp in range(j+1, cols):
                        if land[i][tmp] == 0:
                            break
                        else:
                            bottomright[1] += 1

                    count_rectangle(topleft, bottomright)
                    ret.append( topleft + bottomright )

        return ret
