#include <algorithm>
#include <numeric>
#include <string>
#include <unordered_map>
#include <vector>

class UnionFind {
public:
    explicit UnionFind(int n) : parent(n), sz(n, 1) {
        std::iota(parent.begin(), parent.end(), 0);
    }

    int find(int x) {
        if (parent[x] != x) {
            parent[x] = find(parent[x]);
        }
        return parent[x];
    }

    void unite(int a, int b) {
        int ra = find(a);
        int rb = find(b);
        if (ra == rb) return;
        if (sz[ra] < sz[rb]) std::swap(ra, rb);
        parent[rb] = ra;
        sz[ra] += sz[rb];
    }

private:
    std::vector<int> parent;
    std::vector<int> sz;
};

class Solution {
public:
    std::string smallestStringWithSwaps(std::string s, const std::vector<std::vector<int>>& pairs) {
        int n = static_cast<int>(s.size());
        UnionFind uf(n);

        for (const auto& p : pairs) {
            uf.unite(p[0], p[1]);
        }

        std::unordered_map<int, std::vector<int>> compIndices;
        std::unordered_map<int, std::vector<char>> compChars;

        for (int i = 0; i < n; ++i) {
            int root = uf.find(i);
            compIndices[root].push_back(i);
            compChars[root].push_back(s[i]);
        }

        std::string result = s;
        for (auto& [root, indices] : compIndices) {
            auto& chars = compChars[root];
            std::sort(indices.begin(), indices.end());
            std::sort(chars.begin(), chars.end());

            for (std::size_t i = 0; i < indices.size(); ++i) {
                result[indices[i]] = chars[i];
            }
        }

        return result;
    }
};