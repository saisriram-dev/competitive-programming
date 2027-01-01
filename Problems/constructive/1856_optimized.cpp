#include <bits/stdc++.h>
using namespace std;
using ll = long long;

void solve() {
    int n;
    cin >> n;
    vector<ll> a(n);
    for (auto &x : a) cin >> x;

    ll ones = 0;
    ll total = 0;
    for (auto &x : a) {
        if (x == 1) {
            ones += 1;
        }

        total += x;
    }

    ll shortfall = total - (2 * ones + (n - ones));
    if (n > 1 && shortfall >= 0) {
        cout << "YES\n";
    } else {
        cout << "NO\n";
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t = 1;
    cin >> t;
    while (t--) solve();
}
