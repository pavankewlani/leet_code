class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        largest=-1
        second=-1
        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > largest:
                    second = largest
                    largest = d
                elif second < d < largest:
                    second = d
        return second