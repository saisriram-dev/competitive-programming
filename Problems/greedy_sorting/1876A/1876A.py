import sys

input = sys.stdin.readline


def solve():
    n, p = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    cost = p
    rem = n - 1

    for bi, ai in sorted(zip(b, a)):
        if bi >= p or rem == 0:
            break

        take = min(rem, ai)
        cost += bi * take
        rem -= take

    return cost + p * rem


t = int(input())
for _ in range(t):
    print(solve())
