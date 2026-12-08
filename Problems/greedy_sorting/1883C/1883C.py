import sys

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    if k == 4:
        if any(x % 4 == 0 for x in a):
            return 0

        evens = sum(1 for x in a if x % 2 == 0)

        if evens == 1:
            return 1
        elif evens >= 2:
            return 0
        elif any(x % 4 == 3 for x in a):
            return 1
        else:
            return 2

    # k = 2, 3, 5 (prime)
    best = k
    for x in a:
        r = x % k
        if r == 0:
            return 0
        best = min(best, k - r)
    return best


t = int(input())
for _ in range(t):
    print(solve())
