"""
Problem   : Longest Substring Without Repeating Characters
Platform  : LeetCode #3
Link      : https://leetcode.com/problems/longest-substring-without-repeating-characters/
Difficulty: Medium
Pattern   : Sliding Window (variable size) + Set
Date      : 2026-12-19

Approach:
  1. Brute force: check every substring for repeated characters -> O(n^2) or worse
  2. Optimized: keep a window s[left..right] and a set `seen` of its characters
  3. `right` moves over every character of s
  4. While s[right] is already in `seen`: remove s[left] from `seen`
     and move left forward (shrink the window until the duplicate is gone)
  5. Add s[right] to `seen`
  6. Update best = max(best, right - left + 1)
  7. Return best

Time  : O(n)   (each character is added once and removed at most once)
Space : O(k)   (k = number of distinct characters, at most the alphabet size)

Notes / Mistakes:
  - Use `while`, not `if`: more than one character may need to be removed
  - Remove s[left] from the set BEFORE doing left += 1
  - Window length = right - left + 1
"""

class Solution:
    def lengthOfLongestSubstring(self, s):
        seen = set()
        left = 0
        best = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            best = max(best, right - left + 1)

        return best


if __name__ == "__main__":
    assert Solution().lengthOfLongestSubstring("abcabcbb") == 3
    assert Solution().lengthOfLongestSubstring("bbbbb") == 1
    assert Solution().lengthOfLongestSubstring("pwwkew") == 3
    assert Solution().lengthOfLongestSubstring("") == 0
    assert Solution().lengthOfLongestSubstring(" ") == 1
    assert Solution().lengthOfLongestSubstring("dvdf") == 3
    print("All tests passed")