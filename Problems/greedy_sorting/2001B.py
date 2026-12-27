import sys

input = sys.stdin.readline


def solve():
    n = int(input())

    if n % 2 == 0:
        return -1

    a = [-1] * n

    j = 0
    for i in range(n // 2):
        a[i] = n - j
        j += 2

    a[n // 2] = 1

    j = 2
    for i in range(n // 2 + 1, n):
        a[i] = j
        j += 2

    return " ".join(map(str, a))


t = int(input())
for _ in range(t):
    print(solve())
