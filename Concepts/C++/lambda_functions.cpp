#include <bits/stdc++.h>
using namespace std;

/*
Template:
sort(v.begin(), v.end(), [](const auto &a, const auto &b) {
    return a ? b; // or any other comparison logic
});
*/

int main() {
    vector<pair<int,int>> v = {{1,5}, {2,3}, {3,4}};
    vector<string> fruits = {"pear", "apple", "banana", "kiwi"};

    // "a goes first if its .second is smaller than b's .second." Result: {2,3}, {3,4}, {1,5}.
    sort(v.begin(), v.end(), [](const auto &a, const auto &b) {
        return a.second < b.second;
    });

    sort(fruits.begin(), fruits.end(), [](const auto &a, const auto &b) {
        return a.size() < b.size();
    });

}
