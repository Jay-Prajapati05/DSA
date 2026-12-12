"""
Problem   : Merge Sorted Array
Platform  : LeetCode #88
Link      : https://leetcode.com/problems/merge-sorted-array/
Difficulty: Easy
Pattern   : Two Pointers (fill from the back)
Date      : 2026-12-12

Approach:
  1. Brute force: copy nums2 into the end of nums1, then sort -> O((m+n) log(m+n))
  2. Optimized: use three pointers: i = m-1, j = n-1, k = m+n-1
  3. Compare nums1[i] and nums2[j], and put the bigger one at nums1[k]
  4. Move the pointer you took from, and move k one step left
  5. Repeat until all of nums2 is placed (j < 0)
  6. If nums1 elements are left, they are already in the right place

Time  : O(m + n)
Space : O(1)

Notes / Mistakes:
  - Fill from the BACK, otherwise unread elements of nums1 get overwritten
  - Loop on `j >= 0`, not on `i`, because leftover nums1 elements need no work
  - Check `i >= 0` before reading nums1[i], since i can become -1
"""

class Solution:
    def merge(self, nums1, m, nums2, n):
        i = m - 1
        j = n - 1
        k = m + n - 1

        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1


if __name__ == "__main__":
    nums1 = [1, 2, 3, 0, 0, 0]
    Solution().merge(nums1, 3, [2, 5, 6], 3)
    assert nums1 == [1, 2, 2, 3, 5, 6]

    nums1 = [4, 5, 6, 0, 0, 0]
    Solution().merge(nums1, 3, [1, 2, 3], 3)
    assert nums1 == [1, 2, 3, 4, 5, 6]

    nums1 = [1]
    Solution().merge(nums1, 1, [], 0)
    assert nums1 == [1]

    nums1 = [0]
    Solution().merge(nums1, 0, [1], 1)
    assert nums1 == [1]

    print("All tests passed")