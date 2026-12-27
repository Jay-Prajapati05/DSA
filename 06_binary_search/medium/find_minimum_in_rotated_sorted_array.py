"""
Problem   : Find Minimum in Rotated Sorted Array
Platform  : LeetCode #153
Link      : https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
Difficulty: Medium
Pattern   : Binary Search (rotated array, compare mid with right)
Date      : 2026-12-27

Approach:
  1. Brute force: return min(nums) -> O(n)
  2. A rotated sorted array has one "drop point" (e.g. 7 -> 0), and that is the minimum
  3. left = 0, right = len(nums) - 1
  4. While left < right: mid = left + (right - left) // 2
  5. If nums[mid] > nums[right], the drop point is to the right of mid: left = mid + 1
  6. Otherwise the part from mid to right is sorted, so the minimum is at mid
     or to its left: right = mid  (mid itself can be the answer)
  7. When left == right, that index holds the minimum, so return nums[left]

Time  : O(log n)
Space : O(1)

Notes / Mistakes:
  - Loop on `left < right` (not `<=`), and use `right = mid` (not mid - 1)
  - Compare nums[mid] with nums[right], not with nums[left]
  - If the array is not rotated, nums[mid] <= nums[right] every time, so right keeps
    moving left and the answer is nums[0]
  - This version assumes all elements are unique (as the problem guarantees)
"""

class Solution:
    def findMin(self, nums):
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]


if __name__ == "__main__":
    assert Solution().findMin([3, 4, 5, 1, 2]) == 1
    assert Solution().findMin([4, 5, 6, 7, 0, 1, 2]) == 0
    assert Solution().findMin([11, 13, 15, 17]) == 11
    assert Solution().findMin([2, 1]) == 1
    assert Solution().findMin([1]) == 1
    assert Solution().findMin([5, 1, 2, 3, 4]) == 1
    print("All tests passed")