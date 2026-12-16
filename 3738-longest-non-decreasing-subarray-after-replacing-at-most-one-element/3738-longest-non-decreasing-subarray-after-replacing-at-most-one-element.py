class Solution(object):
    def longestSubarray(self, nums):
        size = len(nums)
        if size <= 2:
            return size

        left_len = [1] * size
        right_len = [1] * size

        for idx in range(1, size):
            if nums[idx] >= nums[idx - 1]:
                left_len[idx] = left_len[idx - 1] + 1

        for idx in range(size - 2, -1, -1):
            if nums[idx] <= nums[idx + 1]:
                right_len[idx] = right_len[idx + 1] + 1

        best = max(left_len)

        for idx in range(size):
            prev_run = left_len[idx - 1] if idx > 0 else 0
            next_run = right_len[idx + 1] if idx + 1 < size else 0

            if idx > 0 and idx + 1 < size and nums[idx - 1] <= nums[idx + 1]:
                best = max(best, prev_run + 1 + next_run)
            else:
                best = max(best, max(prev_run, next_run) + 1)

        return best
