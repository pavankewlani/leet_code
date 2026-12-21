class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n1, n2 = len(s1), len(s2)
        failed = set()

        def dfs(i, j, diff):
            if i == n1 and j == n2:
                return diff == 0

            state = (i, j, diff)
            if state in failed:
                return False

            if i < n1 and s1[i].isdigit():
                val = 0
                k = i
                while k < n1 and s1[k].isdigit():
                    val = val * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + val):
                        return True
            elif j < n2 and s2[j].isdigit():
                val = 0
                k = j
                while k < n2 and s2[k].isdigit():
                    val = val * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - val):
                        return True
            elif diff < 0:
                if i < n1 and s1[i].islower() and dfs(i + 1, j, diff + 1):
                    return True
            elif diff > 0:
                if j < n2 and s2[j].islower() and dfs(i, j + 1, diff - 1):
                    return True
            else:
                if i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0):
                    return True

            failed.add(state)
            return False

        return dfs(0, 0, 0)
