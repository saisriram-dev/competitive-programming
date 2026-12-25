
#include <bits/stdc++.h>
using namespace std;

using ll = long long;

void solve() {
    int n;
    cin >> n;

    vector<ll> a(n);

    for (auto &x : a) cin >> x;

    ll min_moves = 0;

    for (int i = 1; i < n; ++i) {
        if (a[i] < a[i - 1]) {
            min_moves += a[i - 1] - a[i];
            a[i] = a[i - 1];
        }
    }

    cout << min_moves << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();
}
