class Solution {
public:
    vector<bool> getReachable(int start, int n, const vector<vector<int>>& adj) {
        vector<bool> visited(n, false);
        queue<int> q;
        visited[start] = true;
        q.push(start);

        while (!q.empty()) {
            int curr = q.front();
            q.pop();
            for (int nxt : adj[curr]) {
                if (!visited[nxt]) {
                    visited[nxt] = true;
                    q.push(nxt);
                }
            }
        }
        return visited;
    }

    vector<bool> friendRequests(int n, vector<vector<int>>& restrictions, vector<vector<int>>& requests) {
        vector<bool> results(requests.size(), false);
        vector<vector<int>> adj(n);

        for (int j = 0; j < requests.size(); j++) {
            int u = requests[j][0];
            int v = requests[j][1];

            vector<bool> reachU = getReachable(u, n, adj);
            if (reachU[v]) {
                results[j] = true;
                continue;
            }

            vector<bool> reachV = getReachable(v, n, adj);
            bool allowed = true;

            for (int i = 0; i < restrictions.size(); i++) {
                int x = restrictions[i][0];
                int y = restrictions[i][1];

                if ((reachU[x] && reachV[y]) || (reachU[y] && reachV[x])) {
                    allowed = false;
                    break;
                }
            }

            if (allowed) {
                adj[u].push_back(v);
                adj[v].push_back(u);
                results[j] = true;
            }
        }

        return results;
    }
};