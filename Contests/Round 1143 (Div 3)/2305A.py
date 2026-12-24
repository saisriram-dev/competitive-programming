import sys

input = sys.stdin.readline


def solve():
    a, d, l, r, k = map(int, input().split())

    initial = a

    i = 0
    while initial < l and k > 1:
        i += 1
        initial = a + i * d
        k -= 1

    # postpone only if this ring is inside the quiet hour
    if l <= initial <= r:
        initial = r + 1

    return initial + (k - 1) * d


t = int(input())
for _ in range(t):
    print(solve())
