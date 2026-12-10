#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        long long n, p;
        cin >> n >> p;

        vector<long long> a(n), b(n);
        for (auto &x : a) cin >> x;
        for (auto &x : b) cin >> x;

        vector<pair<long long, long long>> v(n);
        for (int i = 0; i < n; i++) v[i] = {b[i], a[i]};
        sort(v.begin(), v.end());

        long long cost = p;      // first share must come from Pak Chanek
        long long rem = n - 1;   // residents still to notify

        for (auto &[bi, ai] : v) {
            if (rem == 0 || bi >= p) break;
            long long take = min(ai, rem);
            cost += take * bi;
            rem -= take;
        }

        cost += rem * p;         // fill the rest with Pak Chanek's shares
        cout << cost << "\n";
    }
    return 0;
}
