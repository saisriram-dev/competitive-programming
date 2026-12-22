import sys

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())
    s = input().strip()

    curr = ""
    res = set()
    for ch in s:
        if ch in ["o", "w", "l"]:
            curr += ch
            res.add(ch)


t = int(input())

for _ in range(t):
    print(solve())
