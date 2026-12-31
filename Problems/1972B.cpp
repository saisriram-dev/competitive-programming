#include <bits/stdc++.h>
using namespace std;
using ll = long long;

void solve() {
    int n;
    cin >> n;

    string seq;
    cin >> seq;

    int u = 0;
    for (int i = 0; i < n; i++) {
        if (seq[i] == 'U') {
            u += 1;
        }
    }

    if (u % 2 == 0) {
        cout << "NO" << '\n';
    } else {
        cout << "YES" << '\n';
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t = 1;
    cin >> t;
    while (t--) solve();
}
