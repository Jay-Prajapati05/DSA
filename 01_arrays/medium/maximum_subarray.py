"""
Problem   : Maximum Subarray
Platform  : LeetCode #53
Link      : https://leetcode.com/problems/maximum-subarray/
Difficulty: Medium
Pattern   : Kadane's Algorithm (Dynamic Programming idea)
Date      : 2026-12-11

Approach:
  1. Brute force: compute the sum of every subarray -> O(n^2)
  2. Optimized (Kadane): `current` = best sum of a subarray ending here
  3. Start with current = best = nums[0]
  4. For each next number: current = max(num, current + num)
     (either start fresh at this number, or extend the previous subarray)
  5. Update best = max(best, current)
  6. Return best

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - Do NOT start best at 0, it fails when all numbers are negative
  - Example: [-3, -1, -2] -> answer is -1, not 0
"""

class Solution:
    def maxSubArray(self, nums):
        current = nums[0]
        best = nums[0]

        for num in nums[1:]:
            current = max(num, current + num)
            best = max(best, current)

        return best


if __name__ == "__main__":
    assert Solution().maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert Solution().maxSubArray([1]) == 1
    assert Solution().maxSubArray([5, 4, -1, 7, 8]) == 23
    assert Solution().maxSubArray([-3, -1, -2]) == -1
    print("All tests passed")