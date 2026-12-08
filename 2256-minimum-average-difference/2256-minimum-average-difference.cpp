class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        int n = nums.size();
        long long total = 0;
        for (int x : nums) total += x;
        long long left = 0, best = LLONG_MAX;
        int ans = 0;
        for (int i = 0; i < n; ++i) {
            left += nums[i];
            long long lavg = left / (i + 1);
            long long ravg = (i == n - 1) ? 0 : (total - left) / (n - i - 1);
            long long diff = llabs(lavg - ravg);
            if (diff == 0) return i;
            if (diff < best) {
                best = diff;
                ans = i;
            }
        }
        return ans;
    }
};