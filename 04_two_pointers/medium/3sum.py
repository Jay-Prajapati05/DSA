"""
Problem   : 3Sum
Platform  : LeetCode #15
Link      : https://leetcode.com/problems/3sum/
Difficulty: Medium
Pattern   : Sort + Two Pointers
Date      : 2026-12-18

Approach:
  1. Brute force: three nested loops, then remove duplicates -> O(n^3)
  2. Sort the array first (this lets us skip duplicates and use two pointers)
  3. Fix one number nums[i], then use `left = i + 1` and `right = n - 1`
  4. total = nums[i] + nums[left] + nums[right]
  5. total == 0: save the triplet, move both pointers, and skip equal values
     total < 0: move left forward   |   total > 0: move right backward
  6. Skip nums[i] if it equals nums[i - 1], so the same triplet is not repeated
  7. Stop early when nums[i] > 0 (the sum can never be 0 after that)

Time  : O(n^2)
Space : O(1) extra (ignoring the sort and the output list)

Notes / Mistakes:
  - Skip duplicates for `i` AFTER sorting, otherwise equal values are not adjacent
  - After finding a triplet, move left and right, then skip repeated values
  - The loop for i runs only to n - 3 (range(n - 2)), since two more numbers are needed
"""

class Solution:
    def threeSum(self, nums):
        nums.sort()
        result = []
        n = len(nums)

        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = n - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1

        return result


if __name__ == "__main__":
    assert sorted(Solution().threeSum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert Solution().threeSum([0, 1, 1]) == []
    assert Solution().threeSum([0, 0, 0]) == [[0, 0, 0]]
    assert Solution().threeSum([0, 0, 0, 0]) == [[0, 0, 0]]
    print("All tests passed")