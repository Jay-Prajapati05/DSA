"""
Problem   : Remove Duplicates from Sorted Array
Platform  : LeetCode #26
Link      : https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Difficulty: Easy
Pattern   : Two Pointers (read / write)
Date      : 2026-12-13

Approach:
  1. Brute force: copy unique values into a new list/set -> not in-place, O(n) space
  2. Optimized: the array is sorted, so duplicates sit next to each other
  3. Keep `write = 1` (index 0 is always unique)
  4. Loop `read` from 1 to the end
  5. If nums[read] != nums[read - 1], it is a new unique value:
     put it at nums[write] and do write += 1
  6. Return write (the count of unique elements)

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - Compare with nums[read - 1], not with nums[write - 1] only by habit:
    both work here, but read - 1 is easier to reason about
  - Return the count k, not the array
  - Only the first k elements matter, the rest can be anything
"""

class Solution:
    def removeDuplicates(self, nums):
        if not nums:
            return 0

        write = 1

        for read in range(1, len(nums)):
            if nums[read] != nums[read - 1]:
                nums[write] = nums[read]
                write += 1

        return write


if __name__ == "__main__":
    nums = [1, 1, 2]
    k = Solution().removeDuplicates(nums)
    assert k == 2 and nums[:k] == [1, 2]

    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = Solution().removeDuplicates(nums)
    assert k == 5 and nums[:k] == [0, 1, 2, 3, 4]

    nums = [7]
    k = Solution().removeDuplicates(nums)
    assert k == 1 and nums[:k] == [7]

    print("All tests passed")