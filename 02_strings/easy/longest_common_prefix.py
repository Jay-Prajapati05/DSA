"""
Problem   : Longest Common Prefix
Platform  : LeetCode #14
Link      : https://leetcode.com/problems/longest-common-prefix/
Difficulty: Easy
Pattern   : Prefix Shrinking
Date      : 2026-12-16

Approach:
  1. Brute force: compare character by character at each position in all words
  2. Simple way: take the first word as the starting `prefix`
  3. For each next word, while the word does NOT start with `prefix`,
     remove the last character of `prefix`
  4. When the prefix becomes "", startswith("") is always True, so the loop stops
  5. After checking all words, return `prefix`

Time  : O(S)   (S = total number of characters in all words)
Space : O(1)

Notes / Mistakes:
  - Use word.startswith(prefix), not `prefix in word` (that checks anywhere)
  - If there is no common prefix, the answer is "" (an empty string), not None
  - The constraints guarantee at least one word, so strs[0] is safe
"""

class Solution:
    def longestCommonPrefix(self, strs):
        prefix = strs[0]

        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]

        return prefix


if __name__ == "__main__":
    assert Solution().longestCommonPrefix(["flower", "flow", "flight"]) == "fl"
    assert Solution().longestCommonPrefix(["dog", "racecar", "car"]) == ""
    assert Solution().longestCommonPrefix(["a"]) == "a"
    assert Solution().longestCommonPrefix(["ab", "a"]) == "a"
    print("All tests passed")