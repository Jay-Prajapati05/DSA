"""
Problem   : Move Zeroes
Platform  : LeetCode #283
Link      : https://leetcode.com/problems/move-zeroes/description/
Difficulty: Easy
Pattern   : Two Pointers
Date      : 2026-12-11

Approach:
  1. Brute force: shift every zero to the end one by one -> O(n^2)
  2. Optimized: use two pointers, `read` and `write` (both start at 0)
  3. `read` scans every element of the array
  4. If nums[read] is non-zero, swap it with nums[write], then write += 1
  5. All non-zero numbers end up at the front in the same order
  6. The zeros automatically end up at the back

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - Must be in-place and must not return anything
  - nums = [x for x in nums if x != 0] is WRONG here: it creates a new
    list and does not change the original one
"""

class Solution:
    def moveZeroes(self, nums):
        write = 0

        for read in range(len(nums)):
            if nums[read] != 0:
                nums[write], nums[read] = nums[read], nums[write]
                write += 1


if __name__ == "__main__":
    nums = [0, 1, 0, 3, 12]
    Solution().moveZeroes(nums)
    assert nums == [1, 3, 12, 0, 0]

    nums = [0]
    Solution().moveZeroes(nums)
    assert nums == [0]

    print("All tests passed")