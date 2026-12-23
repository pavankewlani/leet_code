class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        result = 0
        n = len(s)
        last_seen = [-1] * 26

        for i in range(n):
            index = ord(s[i]) - ord('a')
            result += (i - last_seen[index]) * (n - i)
            last_seen[index] = i

        return result
