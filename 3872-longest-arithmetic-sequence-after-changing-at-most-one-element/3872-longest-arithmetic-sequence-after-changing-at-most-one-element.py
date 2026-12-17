class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = len(nums)
        if total <= 2:
            return total
        left = [1] * total
        right = [1] * total
        left[1] = 2
        right[total - 2] = 2
        for index in range(2, total):
            if nums[index] - nums[index - 1] == nums[index - 1] - nums[index - 2]:
                left[index] = left[index - 1] + 1
            else:
                left[index] = 2
        for index in range(total - 3, -1, -1):
            if nums[index + 1] - nums[index] == nums[index + 2] - nums[index + 1]:
                right[index] = right[index + 1] + 1
            else:
                right[index] = 2
        result = 2
        for index in range(total):
            result = max(result, min(total, left[index] + 1))
            result = max(result, min(total, right[index] + 1))
        for index in range(1, total - 1):
            span = nums[index + 1] - nums[index - 1]
            if span % 2 != 0:
                continue
            step = span // 2
            left_part = 2
            if index >= 2 and nums[index - 1] - nums[index - 2] == step:
                left_part = left[index - 1] + 1
            right_part = 1
            if index + 2 < total and nums[index + 2] - nums[index + 1] == step:
                right_part = right[index + 1]
            result = max(result, left_part + right_part)
        return result