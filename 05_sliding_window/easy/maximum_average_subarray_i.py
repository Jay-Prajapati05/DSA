"""
Problem   : Maximum Average Subarray I
Platform  : LeetCode #643
Link      : https://leetcode.com/problems/maximum-average-subarray-i/
Difficulty: Easy
Pattern   : Sliding Window (fixed size)
Date      : 2026-12-19

Approach:
  1. Brute force: compute the sum of every subarray of length k -> O(n * k)
  2. Optimized: the window size k is fixed, so slide it one step at a time
  3. Compute the sum of the first k numbers as `window_sum`
  4. Set `best` = window_sum
  5. For each next index i: window_sum += nums[i] - nums[i - k]
     (add the new number, remove the number that left the window)
  6. Update best = max(best, window_sum)
  7. Return best / k (divide only once, at the end)

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - Do NOT start `best` at 0, it breaks when all numbers are negative
  - Compare sums, not averages; divide by k only at the end
  - The number leaving the window is nums[i - k]
"""

class Solution:
    def findMaxAverage(self, nums, k):
        window_sum = sum(nums[:k])
        best = window_sum

        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            best = max(best, window_sum)

        return best / k


if __name__ == "__main__":
    assert Solution().findMaxAverage([1, 12, -5, -6, 50, 3], 4) == 12.75
    assert Solution().findMaxAverage([5], 1) == 5.0
    assert Solution().findMaxAverage([-1], 1) == -1.0
    assert Solution().findMaxAverage([-3, -1, -2], 2) == -1.5
    print("All tests passed")