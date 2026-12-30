import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    s = ""

    if n == 1:
        return 0

    for _ in range(n - 1):
        s += "0"

    s += "1"

    return s


t = int(input())
for _ in range(t):
    print(solve())
