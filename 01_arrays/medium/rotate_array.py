"""
Problem   : Rotate Array
Platform  : LeetCode #189
Link      : https://leetcode.com/problems/rotate-array/
Difficulty: Medium
Pattern   : Array Reversal
Date      : 2026-12-13

Approach:
  1. Brute force: rotate by one step, k times -> O(n * k)
  2. Slicing nums[-k:] + nums[:-k] works, but uses O(n) extra space
  3. Optimized: reverse trick, k = k % n first (k can be bigger than n)
  4. Reverse the whole array
  5. Reverse the first k elements
  6. Reverse the remaining n - k elements

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - Always do k = k % n, otherwise indexes go out of range when k > n
  - `nums = ...` creates a new list; use `nums[:] = ...` or in-place swaps
  - With k = 0, reverse(0, -1) does nothing, so the array stays as it was
"""

class Solution:
    def rotate(self, nums, k):
        n = len(nums)
        k = k % n

        def reverse(left, right):
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6, 7]
    Solution().rotate(nums, 3)
    assert nums == [5, 6, 7, 1, 2, 3, 4]

    nums = [-1, -100, 3, 99]
    Solution().rotate(nums, 2)
    assert nums == [3, 99, -1, -100]

    nums = [1, 2]
    Solution().rotate(nums, 3)
    assert nums == [2, 1]

    nums = [1]
    Solution().rotate(nums, 0)
    assert nums == [1]

    print("All tests passed")