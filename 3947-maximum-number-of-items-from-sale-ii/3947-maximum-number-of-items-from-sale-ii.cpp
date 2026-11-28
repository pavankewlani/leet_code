class Solution {
public:
    int maximumSaleItems(vector<vector<int>>& items, int budget) {
        int n = items.size();
        vector<int> freq(n + 1, 0);
        long long min_price = 2e9;
        for (int i = 0; i < n; ++i) {
            freq[items[i][0]]++;
            if (items[i][1] < min_price) {
                min_price = items[i][1];
            }
        }
        vector<int> multiples(n + 1, 0);
        for (int f = 1; f <= n; ++f) {
            if (freq[f] == 0) continue;
            for (int m = f; m <= n; m += f) {
                multiples[f] += freq[m];
            }
        }
        vector<pair<long long, long long>> two_copy_items;
        for (int i = 0; i < n; ++i) {
            long long f = items[i][0];
            long long p = items[i][1];
            long long cap = multiples[f] - 1;
            if (cap > 0 && p <= 2 * min_price) {
                two_copy_items.push_back({p, cap});
            }
        }
        sort(two_copy_items.begin(), two_copy_items.end());
        long long rem = budget;
        long long bought_copies = 0;
        long long ans = rem / min_price;
        for (int i = 0; i < (int)two_copy_items.size(); ++i) {
            long long p = two_copy_items[i].first;
            long long cap = two_copy_items[i].second;
            long long take = min(cap, rem / p);
            if (take == 0) break;
            rem -= take * p;
            bought_copies += take * 2;
            ans = max(ans, bought_copies + rem / min_price);
        }
        return (int)ans;
    }
};