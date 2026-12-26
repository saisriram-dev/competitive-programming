import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    s = input().strip()

    i = 0
    seqs = []

    while i < n:
        curr = 0

        if s[i] == "R":
            curr = 1

            while i + 1 < n and s[i + 1] == "R":
                curr += 1
                i += 1

            seqs.append(curr)
            i += 1

        else:
            while i < n and s[i] != "R":
                i += 1

    ans = 0

    for seq in seqs:
        ans += seq // 2

    return ans + s.count("B")


t = int(input())

for _ in range(t):
    print(solve())
