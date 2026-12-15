def solve(n, x, a):
    res = []
    S = 0  # cost of a1..ai
    M = 0  # prefix max
    front = x  # gain from inserting x at the front
    growing = True  # front gain grows while prefix max < x
    for v in a:
        M = max(M, v)
        S += M
        if growing and M < x:
            front += x - M
        else:
            growing = False
        res.append(S + max(front, M))
    return res


print(*solve(4, 9, [7, 2, 6, 10]))  # 18 27 36 46
