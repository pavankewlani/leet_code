class Solution {
public:
    bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
        bool canReplace[128][128] = {false};
        for (int i = 0; i < (int)mappings.size(); i++) {
            canReplace[(int)mappings[i][0]][(int)mappings[i][1]] = true;
        }
        int n = (int)s.size();
        int m = (int)sub.size();
        for (int i = 0; i <= n - m; i++) {
            bool ok = true;
            for (int j = 0; j < m; j++) {
                char a = sub[j];
                char b = s[i + j];
                if (a != b && !canReplace[(int)a][(int)b]) {
                    ok = false;
                    break;
                }
            }
            if (ok) return true;
        }
        return false; 
    }
};