"""GeeksforGeeks: Reverse Array
Link: https://www.geeksforgeeks.org/problems/reverse-an-array/1
Difficulty: Easy | Topic: Array, Two Pointers
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
Two pointers: one at the start, one at the end. Swap the values at both
pointers, then move both pointers one step towards the middle. Repeat
until the pointers meet. This reverses the array in place, with no
extra array needed.
"""


class Solution:
    def reverseArray(self, arr):
        left = 0
        right = len(arr) - 1
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1
        return arr


# Complexity: Time O(n), Space O(1)
