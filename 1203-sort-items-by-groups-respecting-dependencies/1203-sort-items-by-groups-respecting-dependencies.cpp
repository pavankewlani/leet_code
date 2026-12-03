class Solution {
public:
    vector<int> topoSort(vector<vector<int>>& adj, vector<int>& indeg) {
        queue<int> q;
        for (int i=0;i<(int)indeg.size();i++) {
            if (indeg[i]==0) q.push(i);
        }
        vector<int> order;
        while (!q.empty()) {
            int u=q.front();
            q.pop();
            order.push_back(u);
            for (int v : adj[u]) {
                indeg[v]--;
                if (indeg[v]==0) q.push(v);
            }
        }
        if ((int)order.size()!=(int)adj.size()) return {};
        return order;
    }
    vector<int> sortItems(int n, int m, vector<int>& group, vector<vector<int>>& beforeItems) {
        for (int i=0;i<n;i++) {
            if (group[i]==-1) {
                group[i]=m;
                m++;
            }
        }
        vector<vector<int>> itemAdj(n);
        vector<int> itemIndeg(n,0);
        vector<vector<int>> groupAdj(m);
        vector<int> groupIndeg(m,0);
        for (int curr=0;curr<n;curr++) {
            for (int prev : beforeItems[curr]) {
                itemAdj[prev].push_back(curr);
                itemIndeg[curr]++;
                int gPrev=group[prev];
                int gCurr=group[curr];
                if (gPrev!=gCurr) {
                    groupAdj[gPrev].push_back(gCurr);
                    groupIndeg[gCurr]++;
                }
            }
        }
        vector<int> groupOrder=topoSort(groupAdj,groupIndeg);
        if (groupOrder.empty()) return {};
        vector<int> itemOrder=topoSort(itemAdj,itemIndeg);
        if (itemOrder.empty()) return {};
        vector<vector<int>> groupedItems(m);
        for (int item : itemOrder) {
            groupedItems[group[item]].push_back(item);
        }
        vector<int> ans;
        ans.reserve(n);
        for (int g : groupOrder) {
            for (int item : groupedItems[g]) {
                ans.push_back(item);
            }
        }
        return ans;
    }
};