import sys

input = sys.stdin.readline


def solve():
    x, k = map(int, input().split())

    min_steps = 2 * (x // 5) + (0 if x % 5 == 0 else 2 if x % 5 == 4 else 1)
    max_steps = 2 * (x // 3) + (0 if x % 3 == 0 else 1)

    return "YES" if min_steps <= k <= max_steps else "NO"


t = int(input())
for _ in range(t):
    print(solve())
