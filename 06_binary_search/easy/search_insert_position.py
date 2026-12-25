"""
Problem   : Search Insert Position
Platform  : LeetCode #35
Link      : https://leetcode.com/problems/search-insert-position/
Difficulty: Easy
Pattern   : Binary Search (insert position)
Date      : 2026-12-25

Approach:
  1. Brute force: scan from the start until nums[i] >= target -> O(n)
  2. The array is sorted, so use the classic binary search
  3. left = 0, right = len(nums) - 1, mid = left + (right - left) // 2
  4. If nums[mid] == target, return mid
  5. If nums[mid] < target, left = mid + 1; otherwise right = mid - 1
  6. When the loop ends (left > right), the target is not present
  7. At that moment `left` is the insert position: everything before it is
     smaller than the target, everything from it onwards is bigger
  8. Return left

Time  : O(log n)
Space : O(1)

Notes / Mistakes:
  - Return `left`, not -1 and not `right`
  - If the target is bigger than every number, left ends at len(nums)
  - If the target is smaller than every number, left stays at 0
  - Keep the same boundaries as the classic version: `left <= right`, mid + 1, mid - 1
"""

class Solution:
    def searchInsert(self, nums, target):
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

        return left


if __name__ == "__main__":
    assert Solution().searchInsert([1, 3, 5, 6], 5) == 2
    assert Solution().searchInsert([1, 3, 5, 6], 2) == 1
    assert Solution().searchInsert([1, 3, 5, 6], 7) == 4
    assert Solution().searchInsert([1, 3, 5, 6], 0) == 0
    assert Solution().searchInsert([1], 1) == 0
    assert Solution().searchInsert([1], 2) == 1
    print("All tests passed")