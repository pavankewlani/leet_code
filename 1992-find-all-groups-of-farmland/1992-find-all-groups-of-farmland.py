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
            row = land[r]
            prev_row = land[r - 1] if r > 0 else None
            for c in range(cols):
                if row[c] == 1:
                    if prev_row is not None and prev_row[c] == 1:
                        continue
                    if c > 0 and row[c - 1] == 1:
                        continue

                    r2 = r
                    while r2 + 1 < rows and land[r2 + 1][c] == 1:
                        r2 += 1

                    c2 = c
                    while c2 + 1 < cols and row[c2 + 1] == 1:
                        c2 += 1

                    ans.append([r, c, r2, c2])

        return ans
