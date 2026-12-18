"""
Problem   : Container With Most Water
Platform  : LeetCode #11
Link      : https://leetcode.com/problems/container-with-most-water/
Difficulty: Medium
Pattern   : Two Pointers (move the shorter side)
Date      : 2026-12-18

Approach:
  1. Brute force: compute the area of every pair of lines -> O(n^2)
  2. Area = width * min(height[left], height[right])
  3. Optimized: `left` at the start, `right` at the end (the widest container)
  4. Compute the area and update `best` if it is bigger
  5. Move the pointer that points to the SHORTER line inward
     (the shorter line limits the water, moving the taller one can never help)
  6. Repeat while left < right, then return best

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - Water height is the MINIMUM of the two lines, not the maximum
  - Width = right - left (not the number of lines)
  - If both lines are equal, moving either pointer is fine
"""

class Solution:
    def maxArea(self, height):
        left = 0
        right = len(height) - 1
        best = 0

        while left < right:
            width = right - left
            area = width * min(height[left], height[right])
            best = max(best, area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return best


if __name__ == "__main__":
    assert Solution().maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert Solution().maxArea([1, 1]) == 1
    assert Solution().maxArea([4, 3, 2, 1, 4]) == 16
    assert Solution().maxArea([1, 2, 1]) == 2
    print("All tests passed")