#include <bits/stdc++.h>
using namespace std;

int solve(int n, int k, const vector<int>& a) {
    if (k == 4) {
        int evens = 0;
        bool hasMod3 = false;

        for (int x : a) {
            if (x % 4 == 0) return 0;
            if (x % 2 == 0) evens++;
            if (x % 4 == 3) hasMod3 = true;
        }

        if (evens >= 2) return 0;
        if (evens == 1) return 1;
        return hasMod3 ? 1 : 2;
    }

    // k = 2, 3, 5 (prime)
    int best = k;
    for (int x : a) {
        int r = x % k;
        if (r == 0) return 0;
        best = min(best, k - r);
    }
    return best;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        int n, k;
        cin >> n >> k;

        vector<int> a(n);
        for (int i = 0; i < n; i++) cin >> a[i];

        cout << solve(n, k, a) << "\n";
    }
    return 0;
}
