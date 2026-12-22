"""LeetCode 88. Merge Sorted Array
Link: https://leetcode.com/problems/merge-sorted-array/
Difficulty: Easy | Topic: Array, Two Pointers
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
nums1 has empty space at the end, so I fill it from the back.
I compare the last real values of both arrays and put the larger one
at the last empty position. Filling from the back means I never
overwrite a value I still need, so no extra array is required.
"""


class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        i, j, k = m - 1, n - 1, m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1


# Complexity: Time O(m + n), Space O(1)
