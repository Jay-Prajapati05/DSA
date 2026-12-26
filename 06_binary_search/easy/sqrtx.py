"""
Problem   : Sqrt(x)
Platform  : LeetCode #69
Link      : https://leetcode.com/problems/sqrtx/
Difficulty: Easy
Pattern   : Binary Search on the Answer
Date      : 2026-12-26

Approach:
  1. Brute force: try 1, 2, 3, ... until i * i > x -> O(sqrt(x))
  2. The answer lies between 0 and x, and "mid * mid <= x" is True for small
     numbers and False for big numbers, so binary search works on the answer
  3. left = 0, right = x, answer = 0
  4. While left <= right: mid = left + (right - left) // 2
  5. If mid * mid <= x, mid is a valid answer: save answer = mid,
     then look for a bigger one with left = mid + 1
  6. Otherwise mid is too big: right = mid - 1
  7. Return answer (the biggest mid that passed the check)

Time  : O(log x)
Space : O(1)

Notes / Mistakes:
  - Save `answer` only when mid * mid <= x, and keep searching to the right
  - Compare mid * mid with x (do not use mid ** 0.5 or math.sqrt)
  - x = 0 and x = 1 must return themselves
  - In C++/Java mid * mid can overflow; Python integers have no such problem
"""

class Solution:
    def mySqrt(self, x):
        left = 0
        right = x
        answer = 0

        while left <= right:
            mid = left + (right - left) // 2

            if mid * mid <= x:
                answer = mid
                left = mid + 1
            else:
                right = mid - 1

        return answer


if __name__ == "__main__":
    assert Solution().mySqrt(4) == 2
    assert Solution().mySqrt(8) == 2
    assert Solution().mySqrt(0) == 0
    assert Solution().mySqrt(1) == 1
    assert Solution().mySqrt(2) == 1
    assert Solution().mySqrt(16) == 4
    assert Solution().mySqrt(2147395599) == 46339
    print("All tests passed")