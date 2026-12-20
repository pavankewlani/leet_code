class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        def sum_subarray_mins():
            stack = []
            total = 0
            for i in range(n + 1):
                cur = nums[i] if i < n else float("-inf")
                while stack and nums[stack[-1]] >= cur:
                    mid = stack.pop()
                    left_bound = stack[-1] if stack else -1
                    right_bound = i
                    total += nums[mid] * (mid - left_bound) * (right_bound - mid)
                stack.append(i)
            return total
        def sum_subarray_maxs():
            stack = []
            total = 0
            for i in range(n + 1):
                cur = nums[i] if i < n else float("inf")
                while stack and nums[stack[-1]] <= cur:
                    mid = stack.pop()
                    left_bound = stack[-1] if stack else -1
                    right_bound = i
                    total += nums[mid] * (mid - left_bound) * (right_bound - mid)
                stack.append(i)
            return total
        return sum_subarray_maxs() - sum_subarray_mins()