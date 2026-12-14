class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m = len(grid)
        n = len(grid[0])
        total = 0
        dp = [[0] * n for _ in range(m)]
        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 1:
                    down = dp[i + 1][j] if i + 1 < m else 0
                    down_left = dp[i + 1][j - 1] if i + 1 < m and j - 1 >= 0 else 0
                    down_right = dp[i + 1][j + 1] if i + 1 < m and j + 1 < n else 0
                    dp[i][j] = 1 + min(down_left, down, down_right)
                    if dp[i][j] > 1:
                        total += dp[i][j] - 1
        inv_dp = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    up = inv_dp[i - 1][j] if i - 1 >= 0 else 0
                    up_left = inv_dp[i - 1][j - 1] if i - 1 >= 0 and j - 1 >= 0 else 0
                    up_right = inv_dp[i - 1][j + 1] if i - 1 >= 0 and j + 1 < n else 0
                    inv_dp[i][j] = 1 + min(up_left, up, up_right)
                    if inv_dp[i][j] > 1:
                        total += inv_dp[i][j] - 1

        return total