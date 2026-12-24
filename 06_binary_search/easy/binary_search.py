"""
Problem   : Binary Search
Platform  : LeetCode #704
Link      : https://leetcode.com/problems/binary-search/
Difficulty: Easy
Pattern   : Binary Search (classic)
Date      : 2026-12-24

Approach:
  1. Brute force: scan the array from the start -> O(n)
  2. The array is sorted, so we can throw away half of it at every step
  3. Set left = 0 and right = len(nums) - 1
  4. While left <= right: mid = left + (right - left) // 2
  5. If nums[mid] == target, return mid
  6. If nums[mid] < target, the target is on the right: left = mid + 1
  7. If nums[mid] > target, the target is on the left: right = mid - 1
  8. If the loop ends, the target is not present, so return -1

Time  : O(log n)
Space : O(1)

Notes / Mistakes:
  - The condition is `left <= right`, not `left < right` (a single element must be checked)
  - Always move to mid + 1 or mid - 1, never to mid, otherwise the loop can run forever
  - mid = left + (right - left) // 2 is the safe way to write the middle index
  - Binary search works only on a SORTED array
"""

class Solution:
    def search(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1


if __name__ == "__main__":
    assert Solution().search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert Solution().search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert Solution().search([5], 5) == 0
    assert Solution().search([5], 2) == -1
    assert Solution().search([2, 5], 5) == 1
    print("All tests passed")