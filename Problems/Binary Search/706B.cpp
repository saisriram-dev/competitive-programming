#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<int> a(n);
    for (auto &x : a) cin >> x;

    sort(a.begin(), a.end());

    int q;
    cin >> q;
    while (q--) {
        int x;
        cin >> x;

        cout << upper_bound(a.begin(), a.end(), x) - a.begin() << '\n';
    }

    return 0;
}
