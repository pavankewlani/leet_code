class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        best_right = [-1] * n

        for i in range(n):
            v = lights[i]
            if v > 0:
                l = 0 if i - v < 0 else i - v
                r = n - 1 if i + v > n - 1 else i + v
                if r > best_right[l]:
                    best_right[l] = r

        covered = -1
        idx = 0
        max_r = -1
        added = 0

        while covered < n - 1:
            while idx < n and idx <= covered + 1:
                if best_right[idx] > max_r:
                    max_r = best_right[idx]
                idx += 1

            if max_r > covered:
                covered = max_r
            else:
                added += 1
                j = covered + 2
                if j > n - 1:
                    j = n - 1
                reach = j + 1
                if reach > n - 1:
                    reach = n - 1
                if reach > covered:
                    covered = reach

        return added

