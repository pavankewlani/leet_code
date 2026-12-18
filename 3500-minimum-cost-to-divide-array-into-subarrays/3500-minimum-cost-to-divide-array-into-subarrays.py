class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        N = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            N[i + 1] = N[i] + nums[i]
            C[i + 1] = C[i] + cost[i]
        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0
        for i in range(1, n + 1):
            best = INF
            ni = N[i]
            ci = C[i]
            for j in range(i):
                v = dp[j] + ni * (ci - C[j]) + k * (C[n] - C[j])
                if v < best:
                    best = v
            dp[i] = best
        return dp[n]
