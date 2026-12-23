
"""
Problem   : Permutation in String
Platform  : LeetCode #567
Link      : https://leetcode.com/problems/permutation-in-string/
Difficulty: Medium
Pattern   : Sliding Window + Hashing (Frequency Array)
Date      : 2026-12-23

Approach:
  - Create frequency arrays for s1 and the initial window of s2.
  - Maintain a fixed-size sliding window of len(s1).
  - Add the incoming character to the window.
  - Remove the outgoing character from the window.
  - Compare frequency arrays after every window slide.
  - Return True if frequencies match, otherwise False.

Time  : O(n + m)
Space : O(1) - Fixed size arrays of 26 characters.

Notes / Mistakes:
  - Window size must always equal len(s1).
  - Check the initial window before sliding.
  - Don't forget to remove the outgoing character.
  - Handle the case where len(s1) > len(s2).
  - Compare character frequencies, not string order.
"""


def solve(s1: str, s2: str) -> bool:
    if len(s1) > len(s2):
        return False

    s1_count = [0] * 26
    window_count = [0] * 26

    
    for i in range(len(s1)):
        s1_count[ord(s1[i]) - ord('a')] += 1
        window_count[ord(s2[i]) - ord('a')] += 1

   
    if s1_count == window_count:
        return True

    
    for i in range(len(s1), len(s2)):
        window_count[ord(s2[i]) - ord('a')] += 1
        window_count[ord(s2[i - len(s1)]) - ord('a')] -= 1

        if s1_count == window_count:
            return True

    return False


if __name__ == "__main__":

    assert solve("ab", "eidbaooo") == True
    assert solve("ab", "eidboaoo") == False
    assert solve("adc", "dcda") == True
    assert solve("hello", "ooolleoooleh") == False
    assert solve("a", "a") == True
    assert solve("abc", "ab") == False

    print("All tests passed ✅")
