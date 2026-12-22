"""CodeChef FLOW004: First and Last Digit
Link: https://www.codechef.com/problems/FLOW004
Difficulty: 420 | Topic: Basic Math, String
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
Read the number as text. The first character is the first digit and
the last character is the last digit. Convert both to int and add.
This works even for very large numbers because I never convert the
whole number.
"""


def solve() -> None:
    t = int(input())
    for _ in range(t):
        n = input().strip()
        print(int(n[0]) + int(n[-1]))


if __name__ == "__main__":
    solve()

# Complexity: Time O(t), Space O(1) extra
