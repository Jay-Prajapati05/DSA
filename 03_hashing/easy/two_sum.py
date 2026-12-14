"""
Problem   : Two Sum
Platform  : LeetCode #1
Link      : https://leetcode.com/problems/two-sum/
Difficulty: Easy
Pattern   : Hashing (complement lookup)
Date      : 2026-12-14

Approach:
  1. Brute force: check every pair of numbers -> O(n^2)
  2. Optimized: create an empty dict `seen` (value -> index)
  3. For each number, compute complement = target - num
  4. If complement is already in `seen`, return [seen[complement], i]
  5. Otherwise store seen[num] = i and move on

Time  : O(n)
Space : O(n)

Notes / Mistakes:
  - Check the complement FIRST, then insert, so the same element is never used twice
  - Store the index as the value, because the answer needs indices, not numbers
"""

class Solution:
    def twoSum(self, nums, target):
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]
            seen[num] = i


if __name__ == "__main__":
    assert Solution().twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert Solution().twoSum([3, 2, 4], 6) == [1, 2]
    assert Solution().twoSum([3, 3], 6) == [0, 1]
    print("All tests passed")