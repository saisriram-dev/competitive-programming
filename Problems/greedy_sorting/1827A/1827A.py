import sys

input = sys.stdin.readline
MOD = 10**9 + 7


def solve():
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    a.sort()
    b.sort()

    greater = 1

    for i in range(n):
        j = i
        sum_greater = 0

        if a[i] < b[j]:
            return 0
        while j < n and a[i] > b[j]:
            sum_greater += 1
            j += 1

        greater *= sum_greater

    return greater % MOD


t = int(input())
for _ in range(t):
    print(solve())
