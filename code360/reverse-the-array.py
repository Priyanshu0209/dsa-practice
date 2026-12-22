"""Code360: Reverse The Array
Link: https://www.naukri.com/code360/problems/reverse-the-array_1262298
Difficulty: Easy | Topic: Array
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
Only the part after index m has to be reversed, the part up to m stays
as it is. In Python, arr[m+1:] is that part, [::-1] reverses it, and
assigning it back into the same slice updates the array in place.
"""


def reverseArray(arr, m):
    arr[m + 1:] = arr[m + 1:][::-1]
    return arr


# Complexity: Time O(n), Space O(n) for the reversed slice copy
