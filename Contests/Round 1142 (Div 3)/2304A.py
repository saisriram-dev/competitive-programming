import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))

    need = max(arr)
    first = arr.index(need)
    last = last = len(arr) - 1 - arr[::-1].index(need)

    if last == n - 1 or first == 0:
        return need - 1
    else:
        return need - 2


t = int(input())
for _ in range(t):
    print(solve())
