class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        rows = len(land)
        cols = len(land[0])
        ans = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    r1, c1 = r, c

                    r2 = r1
                    while r2 + 1 < rows and land[r2 + 1][c1] == 1:
                        r2 += 1

                    c2 = c1
                    while c2 + 1 < cols and land[r1][c2 + 1] == 1:
                        c2 += 1

                    for i in range(r1, r2 + 1):
                        for j in range(c1, c2 + 1):
                            land[i][j] = 0

                    ans.append([r1, c1, r2, c2])

        return ans
        