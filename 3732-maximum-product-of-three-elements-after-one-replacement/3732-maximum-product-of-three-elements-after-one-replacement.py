class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        inf = float("inf")
        max1 = max2 = -inf
        min1 = min2 = inf
        for x in nums:
            if x >= max1:
                max2 = max1
                max1 = x
            elif x > max2:
                max2 = x
            if x <= min1:
                min2 = min1
                min1 = x
            elif x < min2:
                min2 = x
        best_pair = max(
            abs(max1 * max2),
            abs(min1 * min2),
            abs(max1 * min1),
        )
        return 100000 * best_pair