import sys
from collections import Counter

input = sys.stdin.readline


def highest_power(n):
    if n == 0:
        raise ValueError("every power of 2 divides 0")
    return n & -n


def solve():
    n = int(input())
    pos = list(map(int, input().split()))
    pos.sort()

    occupied = set(pos)
    freq = Counter(pos)

    steps = 0
    for key, value in freq.items():
        extra = value - 1
        curr = 0  # distance from the starting pad

        for i in range(extra):
            while key in occupied:
                key += highest_power(key)
                curr += 1

            occupied.add(key)
            steps += curr

    return steps


t = int(input())
for _ in range(t):
    print(solve())
