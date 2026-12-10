class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {}
        n = len(nums)
        for i in range(n):
            pos[nums[i]] = i
        for old_val, new_val in operations:
            idx = pos[old_val]
            nums[idx] = new_val
            pos[new_val] = idx
        return nums