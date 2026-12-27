import sys

input = sys.stdin.readline


def solve():
    n, m, l1, _, l2, _ = map(int, input().split())
    d = l2 - l1

    if n <= l1:
        return "Cat"
    if d > 0:
        return "Fish"
    if d < 0:
        return "Cat"

    return "Fish" if n - l1 > m else "Cat"


t = int(input())
for _ in range(t):
    print(solve())
