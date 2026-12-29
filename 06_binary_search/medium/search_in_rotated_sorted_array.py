"""
Problem   : Search in Rotated Sorted Array
Platform  : LeetCode #33
Link      : https://leetcode.com/problems/search-in-rotated-sorted-array/
Difficulty: Medium
Pattern   : Binary Search (rotated array, find the sorted half)
Date      : 2026-12-29

Approach:
  1. Brute force: scan the whole array -> O(n)
  2. In a rotated sorted array, one half around mid is always sorted
  3. left = 0, right = len(nums) - 1, mid = left + (right - left) // 2
  4. If nums[mid] == target, return mid
  5. If nums[left] <= nums[mid], the LEFT half is sorted:
     - if nums[left] <= target < nums[mid], the target is inside it: right = mid - 1
     - otherwise search the right half: left = mid + 1
  6. Otherwise the RIGHT half is sorted:
     - if nums[mid] < target <= nums[right], the target is inside it: left = mid + 1
     - otherwise search the left half: right = mid - 1
  7. If the loop ends, the target is not present, so return -1

Time  : O(log n)
Space : O(1)

Notes / Mistakes:
  - Use `<=` in `nums[left] <= nums[mid]`, because left can be equal to mid (2 elements)
  - The range check is strict on the mid side and inclusive on the other side
  - Check the sorted half first, only then decide whether the target is inside it
  - This version assumes all elements are unique (as the problem guarantees)
"""

class Solution:
    def search(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


if __name__ == "__main__":
    assert Solution().search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert Solution().search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert Solution().search([1], 0) == -1
    assert Solution().search([1], 1) == 0
    assert Solution().search([3, 1], 1) == 1
    assert Solution().search([5, 1, 3], 5) == 0
    assert Solution().search([1, 3], 3) == 1
    print("All tests passed")