class Solution {
public:
    vector<vector<int>> validArrangement(vector<vector<int>>& pairs) {
        unordered_map<int, vector<int>> adj;
        unordered_map<int, int> outDeg, inDeg;
        for (const auto& p : pairs) {
            adj[p[0]].push_back(p[1]);
            outDeg[p[0]]++;
            inDeg[p[1]]++;
        }
        int start = pairs[0][0];
        for (const auto& [u, deg] : outDeg) {
            if (deg - inDeg[u] == 1) {
                start = u;
                break;
            }
        }
        stack<int> stk;
        vector<int> order;
        stk.push(start);
        while (!stk.empty()) {
            int u = stk.top();
            if (!adj[u].empty()) {
                int v = adj[u].back();
                adj[u].pop_back();
                stk.push(v);
            } else {
                order.push_back(u);
                stk.pop();
            }
        }
        reverse(order.begin(), order.end());
        vector<vector<int>> result;
        result.reserve(pairs.size());
        for (size_t i = 0; i + 1 < order.size(); ++i) result.push_back({order[i], order[i + 1]});
        return result;
    }
};