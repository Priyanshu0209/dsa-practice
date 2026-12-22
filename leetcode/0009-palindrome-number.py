"""LeetCode 9. Palindrome Number
Link: https://leetcode.com/problems/palindrome-number/
Difficulty: Easy | Topic: Math, String
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
A negative number can never be a palindrome because of the minus sign.
For the rest, I read the number backwards as text and compare it with
the original text. If both are the same, it is a palindrome.
"""


class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        text = str(x)
        return text == text[::-1]


# Complexity: Time O(n), Space O(n), where n is the number of digits
