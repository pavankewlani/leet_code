class Solution(object):
    def arrayChange(self, nums, operations):
        pos = [0] * 1000001
        for i, val in enumerate(nums):
            pos[val] = i
        for old_val, new_val in operations:
            idx = pos[old_val]
            nums[idx] = new_val
            pos[new_val] = idx
        return nums