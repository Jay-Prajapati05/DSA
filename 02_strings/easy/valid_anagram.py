"""
Problem   : Valid Anagram
Platform  : LeetCode #242
Link      : https://leetcode.com/problems/valid-anagram/
Difficulty: Easy
Pattern   : Hashing (frequency count)
Date      : 2026-12-14

Approach:
  1. Brute force: sort both strings and compare -> O(n log n)
  2. If the lengths differ, return False immediately
  3. Optimized: build a dict `count` of how many times each character appears in s
  4. For each character in t: if it is not in count, or its count is 0, return False
  5. Otherwise decrease its count by 1
  6. If the loop finishes without returning, return True

Time  : O(n)
Space : O(1)  (at most 26 lowercase letters in the dict)

Notes / Mistakes:
  - Do the length check first, it makes step 4 enough to prove the anagram
  - count.get(ch, 0) avoids a KeyError for a character not seen yet
  - collections.Counter(s) == Counter(t) also works in one line
"""

class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1

        for ch in t:
            if ch not in count or count[ch] == 0:
                return False
            count[ch] -= 1

        return True


if __name__ == "__main__":
    assert Solution().isAnagram("anagram", "nagaram") is True
    assert Solution().isAnagram("rat", "car") is False
    assert Solution().isAnagram("a", "ab") is False
    assert Solution().isAnagram("aacc", "ccac") is False
    print("All tests passed")