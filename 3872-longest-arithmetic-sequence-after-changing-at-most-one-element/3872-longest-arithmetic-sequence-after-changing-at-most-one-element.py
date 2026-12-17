class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 3:
            return n

        L = [1] * n
        L[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2

        R = [1] * n
        R[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2

        # Replacing index 0 or index n - 1 extends the adjacent run by 1
        ans = max(max(L), R[1] + 1, L[n - 2] + 1)

        for i in range(1, n - 1):
            # Option 1: Extend only the left run or only the right run
            if L[i - 1] + 1 > ans:
                ans = L[i - 1] + 1
            if R[i + 1] + 1 > ans:
                ans = R[i + 1] + 1

            # Option 2: Bridge left and right sides through a new value at index i
            diff_span = nums[i + 1] - nums[i - 1]
            if diff_span % 2 == 0:
                d = diff_span // 2
                left_len = L[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                right_len = R[i + 1] if (i + 2 < n and nums[i + 2] - nums[i + 1] == d) else 1
                if left_len + 1 + right_len > ans:
                    ans = left_len + 1 + right_len

        return ans