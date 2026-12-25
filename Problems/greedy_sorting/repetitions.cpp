
#include <bits/stdc++.h>
using namespace std;

using ll = long long;

void solve() {
    string sequence;
    cin >> sequence;

    ll max_len = 1;
    ll curr = 1;

    for (int i = 1; i < sequence.size(); ++i) {
        if (sequence[i] == sequence[i - 1]) {
            curr++;
        }
        else {
            curr = 1;
        }

        max_len = max(max_len, curr);
    }

    cout << max_len << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();
}
