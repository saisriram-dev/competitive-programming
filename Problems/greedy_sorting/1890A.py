import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))

    freq = {}

    for num in arr:
        freq[num] = freq.get(num, 0) + 1

    if len(freq) > 2:
        return "NO"
    elif len(freq) == 2:
        v1, v2 = freq.values()
        if abs(v1 - v2) <= 1:
            return "YES"
        else:
            return "NO"
    else:
        return "YES"


t = int(input())
for _ in range(t):
    print(solve())
