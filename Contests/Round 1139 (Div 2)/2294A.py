import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    s = list(str(input()))

    i = j = 0
    while i < n and j < n and s[i] == s[j]:
        j += 1

    return j - i


t = int(input())
for _ in range(t):
    print(solve())
