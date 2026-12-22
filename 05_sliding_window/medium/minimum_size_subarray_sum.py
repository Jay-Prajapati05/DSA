"""
Problem   : Minimum Size Subarray Sum
Platform  : LeetCode #209
Link      : https://leetcode.com/problems/minimum-size-subarray-sum/
Difficulty: Medium
Pattern   : Sliding Window (variable size, with a sum)
Date      : 2026-12-21

Approach:
  1. Brute force: compute the sum of every subarray -> O(n^2)
  2. Optimized: keep a window nums[left..right] and its sum `window_sum`
  3. `right` moves over every number and adds it to window_sum
  4. While window_sum >= target:
     - update best = min(best, right - left + 1)
     - remove nums[left] from window_sum and move left forward
       (shrink the window to find a shorter one)
  5. If best was never updated, return 0, otherwise return best

Time  : O(n)   (left and right each move at most n steps)
Space : O(1)

Notes / Mistakes:
  - Use `while`, not `if`: the window may shrink several times in one step
  - This works only because all numbers are positive
  - Start best at infinity, and return 0 (not infinity) when no subarray exists
"""

class Solution:
    def minSubArrayLen(self, target, nums):
        left = 0
        window_sum = 0
        best = float("inf")

        for right in range(len(nums)):
            window_sum += nums[right]

            while window_sum >= target:
                best = min(best, right - left + 1)
                window_sum -= nums[left]
                left += 1

        return 0 if best == float("inf") else best


if __name__ == "__main__":
    assert Solution().minSubArrayLen(7, [2, 3, 1, 2, 4, 3]) == 2
    assert Solution().minSubArrayLen(4, [1, 4, 4]) == 1
    assert Solution().minSubArrayLen(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    assert Solution().minSubArrayLen(15, [1, 2, 3, 4, 5]) == 5
    print("All tests passed")