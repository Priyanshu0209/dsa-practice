"""LeetCode 20. Valid Parentheses
Link: https://leetcode.com/problems/valid-parentheses/
Difficulty: Easy | Topic: String, Stack
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
Opening brackets go on a stack. When a closing bracket comes, the top of
the stack must be its matching opening bracket; if it is, I pop it.
At the end the stack must be empty, meaning everything matched.
"""


class Solution:
    def isValid(self, s: str) -> bool:
        matching = {")": "(", "]": "[", "}": "{"}
        stack = []
        for ch in s:
            if ch in matching:
                if not stack or stack[-1] != matching[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
        return not stack


# Complexity: Time O(n), Space O(n)
