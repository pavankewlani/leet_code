class Solution {
public:
    int firstMatchingIndex(string s) {
        int n = static_cast<int>(s.size());
        int left = 0;
        int right = n - 1;

        while (left <= right) {
            if (s[left] == s[right]) {
                return left;
            }
            ++left;
            --right;
        }

        return -1;
    }
};