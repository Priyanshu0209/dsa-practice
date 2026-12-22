"""AtCoder Practice A: Welcome to AtCoder
Link: https://atcoder.jp/contests/practice/tasks/practice_1
Difficulty: Practice | Topic: Input/Output
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
Read one integer, then two integers on the next line, then a string.
Print the sum of the three integers and the string, separated by a space.
"""


def solve() -> None:
    a = int(input())
    b, c = map(int, input().split())
    s = input()
    print(a + b + c, s)


if __name__ == "__main__":
    solve()

# Complexity: Time O(1), Space O(1)
