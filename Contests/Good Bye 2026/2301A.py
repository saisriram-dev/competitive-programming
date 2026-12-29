import sys

input = sys.stdin.readline


def twoSum(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        total = nums[left] + nums[right]

        if total == target:
            return True
        elif total < target:
            left += 1
        else:
            right -= 1

    return False


def solve():
    n = int(input())
    a = list(map(int, input().split()))
    b = set(a)

    erased = set()

    for i in range(2, n):
        if twoSum(a[:i], a[i]):
            erased.add(a[i])

    for num in b:
        if 2 * num in b:
            erased.add(2 * num)

    return len(erased)


t = int(input())

for _ in range(t):
    print(solve())
