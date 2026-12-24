import sys

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))

    if k >= 2:
        return "YES"

    a = arr[:]
    a.sort()

    if a == arr:
        return "YES"
    else:
        return "NO"


t = int(input())
for _ in range(t):
    print(solve())
