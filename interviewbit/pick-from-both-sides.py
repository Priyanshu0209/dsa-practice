"""InterviewBit: Pick from both sides!
Link: https://www.interviewbit.com/problems/pick-from-both-sides/
Difficulty: Very Easy | Topic: Arrays, Sliding Window
Status: Demo seen on 2026-12-22, practice submission pending

Approach (in my words):
I must pick exactly B elements from the left end, the right end, or a mix.
Start by taking all B from the left and note the sum. Then, one by one,
give back one element from the left side and take one from the right side
instead, updating the sum each time. The maximum sum seen over all mixes
is the answer. This checks every possible mix in one pass.
"""


class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def solve(self, A, B):
        total = sum(A[:B])
        best = total
        for i in range(B):
            total -= A[B - 1 - i]
            total += A[len(A) - 1 - i]
            best = max(best, total)
        return best


# Complexity: Time O(B), Space O(1)
