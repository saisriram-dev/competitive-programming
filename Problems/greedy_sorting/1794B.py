import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    a = list(map(int, input().split()))

    for i in range(n):
        if a[i] == 1:
            a[i] = 2

    for i in range(1, n):
        if a[i] % a[i - 1] == 0:
            a[i] += 1

    return " ".join(map(str, a))


t = int(input())
for _ in range(t):
    print(solve())
