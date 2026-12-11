"""
Problem   : Contains Duplicate
Platform  : LeetCode #217
Link      : https://leetcode.com/problems/contains-duplicate/description/
Difficulty: Easy
Pattern   : Hashing (set)
Date      : 2026-12-10

Approach:
  1. Brute force: compare every pair of numbers -> O(n^2)
  2. Optimized: create an empty set called `seen`
  3. For each number, check whether it is already in `seen`
  4. If yes, return True (duplicate found)
  5. If no, add the number to `seen`
  6. After the loop ends, return False

Time  : O(n)
Space : O(n)

Notes / Mistakes:
  - Sorting also works: O(n log n) time, O(1) extra space
"""

class Solution:
    def containsDuplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False


if __name__ == "__main__":
    assert Solution().containsDuplicate([1, 2, 3, 1]) is True
    assert Solution().containsDuplicate([1, 2, 3, 4]) is False
    print("All tests passed")