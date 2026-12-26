#include <bits/stdc++.h>
using namespace std;
using ll = long long;

void solve() {
    int n;
    cin >> n;

    map<ll, int> freq;

    for (int i = 0; i < n; i++) {
        ll x;
        cin >> x;
        freq[x]++;
    }

    int distinct = 0;

    for (auto [x, count] : freq) {
        distinct++;
    }

    cout << distinct << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();
}
