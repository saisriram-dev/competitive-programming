import sys

input = sys.stdin.readline


def solve():
    n, m, l1, _, l2, _ = map(int, input().split())
    d = l2 - l1

    while True:
        # Fish's turn
        if n > l1:
            n += d - 1
        else:
            return "Cat"

        # Cat's turn
        if m > d:
            m += -d - 1
        else:
            return "Fish"


t = int(input())
for _ in range(t):
    print(solve())
