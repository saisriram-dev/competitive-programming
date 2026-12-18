import sys

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    arr.sort()

    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] + arr[i]

    best = 0
    for m in range(k + 1):
        left = 2 * m
        right = n - (k - m)

        if left <= right:
            best = max(best, pref[right] - pref[left])

    return best


t = int(input())
for _ in range(t):
    print(solve())
