class Solution {
public:
    string resultingString(string s) {
        int k = 0;
        for (char c : s) {
            if (k > 0) {
                int d = abs(s[k - 1] - c);
                if (d == 1 || d == 25) {
                    --k;
                    continue;
                }
            }
            s[k++] = c;
        }
        s.resize(k);
        return s;
    }
};