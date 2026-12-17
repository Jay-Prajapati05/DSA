"""
Problem   : Squares of a Sorted Array
Platform  : LeetCode #977
Link      : https://leetcode.com/problems/squares-of-a-sorted-array/
Difficulty: Easy
Pattern   : Two Pointers (fill the result from the back)
Date      : 2026-12-17

Approach:
  1. Simple way: square every number, then sort -> O(n log n)
  2. Problem: a big negative number gives a big square, so the order breaks
  3. Optimized: `left` at the start, `right` at the end of nums
  4. The biggest square is always at one of the two ends
  5. Fill `result` from the back (index n-1 down to 0)
  6. Compare abs(nums[left]) and abs(nums[right]); put the bigger one's square
     at result[k] and move that pointer inward

Time  : O(n)
Space : O(n)  (the output array)

Notes / Mistakes:
  - Compare ABSOLUTE values, not the numbers themselves
  - Fill from the back, because we always find the biggest square first
  - When left == right, both sides are the same element, so either branch works
"""

class Solution:
    def sortedSquares(self, nums):
        n = len(nums)
        result = [0] * n
        left = 0
        right = n - 1

        for k in range(n - 1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                result[k] = nums[left] ** 2
                left += 1
            else:
                result[k] = nums[right] ** 2
                right -= 1

        return result


if __name__ == "__main__":
    assert Solution().sortedSquares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert Solution().sortedSquares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121]
    assert Solution().sortedSquares([5]) == [25]
    assert Solution().sortedSquares([-5, -3]) == [9, 25]
    print("All tests passed")