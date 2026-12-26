#include <bits/stdc++.h>
using namespace std;
using ll = long long;

void solve() {
    int n, m, k;
    cin >> n >> m >> k;

    vector<ll> a(n), b(m);

    for (auto &x : a) cin >> x;
    for (auto &x : b) cin >> x;

    map<int, int> desired;
    for (auto &x : a) {
        desired[x - k] = x + k;
    }

    int occupied = 0;
    for (auto x : b) {
        auto it = desired.upper_bound(x);

        if (it != desired.begin()) {
            --it;

            if (it->first <= x && x <= it->second) {
                occupied++;
                desired.erase(it);
            }
        }
    }

    cout << occupied << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();

    return 0;
}
