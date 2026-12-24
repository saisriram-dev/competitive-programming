import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    layers = [input().strip() for _ in range(n)]

    layers.sort(key=lambda s: s.count("#"), reverse=True)

    for i in range(1, n):
        below = layers[i - 1]
        above = layers[i]
        for j in range(m):
            if above[j] == "#" and below[j] == ".":
                return "NO"

    return "YES"


t = int(input())
for _ in range(t):
    print(solve())
