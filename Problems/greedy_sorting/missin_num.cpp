
#include <bits/stdc++.h>
using namespace std;

using ll = long long;

void solve() {
    int n;
    cin >> n;

    vector<ll> a(n - 1);

    for (auto &x : a) cin >> x;

    ll total_sum = 0;

    for (auto &x : a) {
        total_sum += x;
    }

    ll total = 0;

    for (int i = 1; i <= n; ++i) {
        total += i;
    }

    cout << total - total_sum << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();
}
