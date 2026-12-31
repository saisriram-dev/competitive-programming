#include <bits/stdc++.h>
using namespace std;
using ll = long long;

void solve() {
    int n;
    cin >> n;
    vector<ll> a(n);
    for (auto &x : a) cin >> x;
    int m;
    cin >> m;
    vector<ll> b(m);
    for (auto &x : b) cin >> x;

    sort(a.begin(), a.end());
    sort(b.begin(), b.end());

    int i = 0, j = 0;
    int pairs = 0;
    while (i < n && j < m) {
        if (llabs(a[i] - b[j]) <= 1) {
            pairs++;
            i++;
            j++;
        } else if (b[j] > a[i]) {
            i++;
        } else {
            j++;
        }
    }

    cout << pairs << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    solve();
}
