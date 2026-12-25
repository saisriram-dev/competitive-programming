import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    s = str(input().strip())

    max_cnt = {"<": 0, ">": 0}

    i = 0
    while i < n:
        curr = 1
        while i < n - 1 and s[i] == s[i + 1]:
            curr += 1
            i += 1

        max_cnt[s[i]] = curr if curr > max_cnt[s[i]] else max_cnt[s[i]]
        i += 1

    return max(max_cnt.values()) + 1


t = int(input())
for _ in range(t):
    print(solve())
