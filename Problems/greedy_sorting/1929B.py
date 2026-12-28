import sys

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())

    if k <= 4 * n - 4:
        return (k + 1) // 2
    if k == 4 * n - 3:
        return 2 * n - 1
    return 2 * n


t = int(input())
for _ in range(t):
    print(solve())
