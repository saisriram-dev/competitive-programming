import sys

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())
    word = input().strip()

    freq = {}
    for ch in word:
        freq[ch] = freq.get(ch, 0) + 1

    odd = sum(value % 2 for value in freq.values())

    return "YES" if odd <= k + 1 else "NO"


t = int(input())
for _ in range(t):
    print(solve())
