"""
Problem   : Koko Eating Bananas
Platform  : LeetCode #875
Link      : https://leetcode.com/problems/koko-eating-bananas/
Difficulty: Medium
Pattern   : Binary Search on the Answer (smallest valid value)
Date      : 2026-12-30

Approach:
  1. Brute force: try k = 1, 2, 3, ... until Koko finishes within h hours
  2. The speed k lies between 1 and max(piles); a bigger k never takes more hours
  3. So "finishes within h hours" is False for small k and True for big k
  4. left = 1, right = max(piles), answer = right
  5. mid = left + (right - left) // 2
  6. hours = sum of ceil(pile / mid) for every pile,
     written with integers as (pile + mid - 1) // mid
  7. If hours <= h, mid works: save answer = mid and try a smaller speed (right = mid - 1)
  8. Otherwise mid is too slow: left = mid + 1
  9. Return answer (the smallest speed that worked)

Time  : O(n log m)   (n = number of piles, m = max(piles))
Space : O(1)

Notes / Mistakes:
  - Start left at 1, not 0 (we divide by mid)
  - Use integer ceiling (pile + mid - 1) // mid; math.ceil(pile / mid) can be wrong with floats
  - Sqrt(x) searched for the BIGGEST valid value (move left); here we want the
    SMALLEST valid value (move right)
  - A valid mid is saved as answer, and we keep searching to the left
"""

class Solution:
    def minEatingSpeed(self, piles, h):
        left = 1
        right = max(piles)
        answer = right

        while left <= right:
            mid = left + (right - left) // 2
            hours = sum((pile + mid - 1) // mid for pile in piles)

            if hours <= h:
                answer = mid
                right = mid - 1
            else:
                left = mid + 1

        return answer


if __name__ == "__main__":
    assert Solution().minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert Solution().minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert Solution().minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    assert Solution().minEatingSpeed([1], 1) == 1
    assert Solution().minEatingSpeed([312884470], 312884469) == 2
    print("All tests passed")