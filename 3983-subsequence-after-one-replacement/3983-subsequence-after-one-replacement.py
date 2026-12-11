class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n = len(s)
        m = len(t)

        pref = [-1] * (n + 1)
        pref[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pref[i + 1] = j

        if pref[n] != -1:
            return True

        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        for i in range(n):
            if pref[i] == -1:
                continue
            right_bound = m if i + 1 == n else suff[i + 1]
            if right_bound != -1 and pref[i] < right_bound:
                return True

        return False