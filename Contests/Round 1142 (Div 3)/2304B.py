import sys

input = sys.stdin.readline


def solve():
    s = input().strip()

    if s[-1] == "L":
        return -1

    req = 1

    for ch in reversed(s):
        if ch == "S":
            req = 2 * req + 1
        else:
            req += 1

    return req


t = int(input())

for _ in range(t):
    print(solve())
