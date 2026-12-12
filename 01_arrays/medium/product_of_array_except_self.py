"""
Problem   : Product of Array Except Self
Platform  : LeetCode #238
Link      : https://leetcode.com/problems/product-of-array-except-self/
Difficulty: Medium
Pattern   : Prefix / Suffix Product
Date      : 2026-12-12

Approach:
  1. Brute force: for each index, multiply all other numbers -> O(n^2)
  2. Division is not allowed (and it also breaks when the array has a 0)
  3. answer[i] = (product of everything left of i) * (product of everything right of i)
  4. Pass 1 (left to right): store the running left product in result[i],
     then multiply the running prefix by nums[i]
  5. Pass 2 (right to left): multiply result[i] by the running suffix,
     then multiply the running suffix by nums[i]
  6. Return result

Time  : O(n)
Space : O(1) extra (the output array is not counted)

Notes / Mistakes:
  - Save the product into result[i] BEFORE multiplying by nums[i],
    because nums[i] itself must be excluded
  - Start both prefix and suffix at 1, not 0
"""

class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        result = [1] * n

        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result


if __name__ == "__main__":
    assert Solution().productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert Solution().productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert Solution().productExceptSelf([2, 3]) == [3, 2]
    print("All tests passed")