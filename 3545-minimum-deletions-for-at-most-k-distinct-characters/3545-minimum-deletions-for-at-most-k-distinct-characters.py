class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        counts = [0] * 26
        for ch in s:
            counts[ord(ch) - ord('a')] += 1

        frequencies = sorted(count for count in counts if count > 0)
        distinct = len(frequencies)
        if distinct <= k:
            return 0

        return sum(frequencies[:distinct - k])