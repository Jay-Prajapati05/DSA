"""
Problem   : Two Sum II - Input Array Is Sorted
Platform  : LeetCode #167
Link      : https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Difficulty: Medium
Pattern   : Two Pointers (sorted array)
Date      : 2026-12-17

Approach:
  1. Brute force: check every pair -> O(n^2)
  2. The dict method (Two Sum I) works, but needs O(n) extra space
  3. Optimized: the array is sorted, so use two pointers
  4. `left` = 0 (smallest number), `right` = n - 1 (biggest number)
  5. current = numbers[left] + numbers[right]
  6. If current == target, return [left + 1, right + 1]  (answer is 1-indexed)
  7. If current < target, move left forward (we need a bigger sum)
  8. If current > target, move right backward (we need a smaller sum)

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - The answer is 1-indexed, so add 1 to both indices
  - This only works because the array is SORTED
  - Exactly one solution exists, so the loop always returns inside
"""

class Solution:
    def twoSum(self, numbers, target):
        left = 0
        right = len(numbers) - 1

        while left < right:
            current = numbers[left] + numbers[right]

            if current == target:
                return [left + 1, right + 1]
            elif current < target:
                left += 1
            else:
                right -= 1


if __name__ == "__main__":
    assert Solution().twoSum([2, 7, 11, 15], 9) == [1, 2]
    assert Solution().twoSum([2, 3, 4], 6) == [1, 3]
    assert Solution().twoSum([-1, 0], -1) == [1, 2]
    assert Solution().twoSum([1, 2, 3, 4, 4, 9, 56, 90], 8) == [4, 5]
    print("All tests passed")