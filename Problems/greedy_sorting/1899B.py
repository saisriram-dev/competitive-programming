import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    a = list(map(int, input().split()))

    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] + a[i]

    best = 0
    for k in range(1, n + 1):
        if n % k:
            continue

        sums = [pref[i + k] - pref[i] for i in range(0, n, k)]
        best = max(best, max(sums) - min(sums))

    return best


t = int(input())
for _ in range(t):
    print(solve())
