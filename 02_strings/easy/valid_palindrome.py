"""
Problem   : Valid Palindrome
Platform  : LeetCode #125
Link      : https://leetcode.com/problems/valid-palindrome/
Difficulty: Easy
Pattern   : Two Pointers (from both ends)
Date      : 2026-12-15

Approach:
  1. Simple way: build a cleaned lowercase string and compare it with its reverse
     -> O(n) time, but O(n) extra space
  2. Optimized: put `left` at the start and `right` at the end
  3. Move `left` forward while s[left] is not alphanumeric
  4. Move `right` backward while s[right] is not alphanumeric
  5. Compare s[left].lower() and s[right].lower(); if different, return False
  6. Move both pointers inward; if the loop ends, return True

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - Keep `left < right` inside the inner while loops too, or the pointers can cross
  - Digits count as alphanumeric, so "0P" is False
  - An empty or only-symbols string is a palindrome (True)
"""

class Solution:
    def isPalindrome(self, s):
        left = 0
        right = len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True


if __name__ == "__main__":
    assert Solution().isPalindrome("A man, a plan, a canal: Panama") is True
    assert Solution().isPalindrome("race a car") is False
    assert Solution().isPalindrome(" ") is True
    assert Solution().isPalindrome("0P") is False
    print("All tests passed")