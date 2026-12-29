import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    x, y = map(int, input().split())

    if x == 1 or x == n or y == 1 or y == m:
        return "Alice"
    else:
        if (n * m - 9) % 2 == 0:
            return "Bob"
        else:
            return "Alice"


t = int(input())
for _ in range(t):
    print(solve())
