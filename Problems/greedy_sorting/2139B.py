import sys

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    a.sort()

    ans = 0
    for i in range(n - 1, -1, -1):
        ans += a[i] * k
        k -= 1

        if k == 0:
            break

    return ans


t = int(input())
for _ in range(t):
    print(solve())
