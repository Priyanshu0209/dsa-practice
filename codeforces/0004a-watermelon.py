"""Codeforces 4A: Watermelon
Link: https://codeforces.com/problemset/problem/4/A
Difficulty: 800 | Topic: Math, Brute Force
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
The watermelon must split into two positive even parts. That is possible
only when the weight is even and greater than 2, because 2 can only split
as 1 + 1, which are odd. So: YES if w is even and w > 2, else NO.
"""


def solve() -> None:
    w = int(input())
    print("YES" if w > 2 and w % 2 == 0 else "NO")


if __name__ == "__main__":
    solve()

# Complexity: Time O(1), Space O(1)
