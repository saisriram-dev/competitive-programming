import sys
from math import gcd

input = sys.stdin.readline


def solve():
    a, b = map(int, input().split())
    low = max(a, b)

    if a == b:
        return -1

    for i in range(1, low + 1):
        if gcd(a, i) != gcd(b, i):
            return i


t = int(input())
for _ in range(t):
    print(solve())
