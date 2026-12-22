"""LeetCode 13. Roman to Integer
Link: https://leetcode.com/problems/roman-to-integer/
Difficulty: Easy | Topic: Hash Map, String
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
Each Roman symbol has a value. I go left to right: if the current symbol
is smaller than the next one (like I before V in IV), I subtract it,
otherwise I add it. That one rule handles all the special cases.
"""


class Solution:
    def romanToInt(self, s: str) -> int:
        values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0
        for i, ch in enumerate(s):
            if i + 1 < len(s) and values[ch] < values[s[i + 1]]:
                total -= values[ch]
            else:
                total += values[ch]
        return total


# Complexity: Time O(n), Space O(1)
