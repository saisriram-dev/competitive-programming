import sys

input = sys.stdin.readline
MOD = 10**9 + 7


def solve():
    n = int(input())
    a = sorted(map(int, input().split()))
    b = sorted(map(int, input().split()))

    j = 0
    ans = 1
    for i in range(n):
        while j < n and b[j] < a[i]:
            j += 1
        if j - i <= 0:
            return 0
        ans = ans * (j - i) % MOD
    return ans


t = int(input())
for _ in range(t):
    print(solve())
