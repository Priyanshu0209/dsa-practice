"""LeetCode 1. Two Sum
Link: https://leetcode.com/problems/two-sum/
Difficulty: Easy | Topic: Array, Hash Map
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
For each number, the other number I need is complement = target - num.
I keep a dictionary `seen` of numbers I have already passed, with their index.
If the complement is already in `seen`, I have found the pair.
Otherwise I store the current number and move on. One pass is enough.
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []


# Complexity: Time O(n), Space O(n)
