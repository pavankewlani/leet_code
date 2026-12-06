class Solution {
public:
    vector<vector<int>> validArrangement(vector<vector<int>>& pairs) {
int n = static_cast<int>(pairs.size());
        vector<int> vals;
        vals.reserve(n * 2);

        for (const auto& p : pairs) {
            vals.push_back(p[0]);
            vals.push_back(p[1]);
        }

        sort(vals.begin(), vals.end());
        vals.erase(unique(vals.begin(), vals.end()), vals.end());

        auto getId = [&](int x) -> int {
            return static_cast<int>(lower_bound(vals.begin(), vals.end(), x) - vals.begin());
        };

        int m = static_cast<int>(vals.size());
        vector<vector<int>> adj(m);
        vector<int> inDeg(m, 0), outDeg(m, 0);

        for (const auto& p : pairs) {
            int u = getId(p[0]);
            int v = getId(p[1]);
            adj[u].push_back(v);
            outDeg[u]++;
            inDeg[v]++;
        }

        for (int i = 0; i < m; ++i) {
            if (!adj[i].empty()) {
                adj[i].reserve(outDeg[i]);
            }
        }

        int start = getId(pairs[0][0]);
        for (int i = 0; i < m; ++i) {
            if (outDeg[i] - inDeg[i] == 1) {
                start = i;
                break;
            }
        }

        vector<int> stk;
        stk.reserve(n + 1);
        stk.push_back(start);

        vector<int> order;
        order.reserve(n + 1);

        while (!stk.empty()) {
            int u = stk.back();
            if (!adj[u].empty()) {
                int v = adj[u].back();
                adj[u].pop_back();
                stk.push_back(v);
            } else {
                order.push_back(u);
                stk.pop_back();
            }
        }

        reverse(order.begin(), order.end());

        vector<vector<int>> result;
        result.reserve(n);
        for (int i = 0; i + 1 < static_cast<int>(order.size()); ++i) {
            result.push_back({vals[order[i]], vals[order[i + 1]]});
        }

        return result;
    }
};