#include <bits/stdc++.h>
using namespace std;
using ll = long long;

void solve() {
    int n;
    cin >> n;
    vector<ll> a(n);
    for (auto &x : a) cin >> x;

    vector<ll> b(n, 0);
    for (int i = 0; i < n; ++i) {
        if (a[i] > 1) {
            b[i] = 1;
        } else {
            b[i] = 2;
        }
    }

    ll sum_a = accumulate(a.begin(), a.end(), 0LL);
    ll sum_b = accumulate(b.begin(), b.end(), 0LL);

    ll shortfall = sum_a - sum_b;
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
