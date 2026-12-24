import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))

    if arr[0] == min(arr):
        return "YES"
    else:
        return "NO"


t = int(input())
for _ in range(t):
    print(solve())
