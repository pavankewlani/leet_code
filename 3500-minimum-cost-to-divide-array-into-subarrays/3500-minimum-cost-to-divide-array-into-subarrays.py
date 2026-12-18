class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)

        for index in range(n):
            pref_nums[index + 1] = pref_nums[index] + nums[index]
            pref_cost[index + 1] = pref_cost[index] + cost[index]

        total_cost = pref_cost[n]
        dp = [0] * (n + 1)

        for start in range(n - 1, -1, -1):
            remaining_cost = total_cost - pref_cost[start]
            extra_k_cost = k * remaining_cost
            best = float("inf")

            for end in range(start, n):
                sub_cost = pref_cost[end + 1] - pref_cost[start]
                current = pref_nums[end + 1] * sub_cost + extra_k_cost + dp[end + 1]
                if current < best:
                    best = current

            dp[start] = best

        return dp[0]
        