class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {}
        for i in range(len(nums)):
            pos[nums[i]] = i
        for i in range(len(operations)):
            old_val = operations[i][0]
            new_val = operations[i][1]
            idx = pos[old_val]
            nums[idx] = new_val
            pos[new_val] = idx
        return nums