"""
Problem   : Group Anagrams
Platform  : LeetCode #49
Link      : https://leetcode.com/problems/group-anagrams/
Difficulty: Medium
Pattern   : Hashing (sorted word as key)
Date      : 2026-12-15

Approach:
  1. Brute force: compare every word with every other word -> too slow
  2. Anagrams become the same string when their letters are sorted
     ("eat", "tea", "ate" -> "aet")
  3. Create a dict `groups` (sorted word -> list of original words)
  4. For each word, build key = "".join(sorted(word))
  5. Append the original word to groups[key]
  6. Return list(groups.values())

Time  : O(n * k log k)   (n words, k = longest word length)
Space : O(n * k)

Notes / Mistakes:
  - A list cannot be a dict key; use a string (or tuple) as the key
  - The order of the groups does not matter, so tests compare sorted results
  - Faster key: a tuple of 26 letter counts gives O(n * k) time
"""

class Solution:
    def groupAnagrams(self, strs):
        groups = {}

        for word in strs:
            key = "".join(sorted(word))

            if key not in groups:
                groups[key] = []
            groups[key].append(word)

        return list(groups.values())


if __name__ == "__main__":
    result = Solution().groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(group) for group in result) == [
        ["ate", "eat", "tea"],
        ["bat"],
        ["nat", "tan"],
    ]

    assert Solution().groupAnagrams([""]) == [[""]]
    assert Solution().groupAnagrams(["a"]) == [["a"]]

    print("All tests passed")