"""
Problem   : Top K Frequent Elements
Platform  : LeetCode #347
Link      : https://leetcode.com/problems/top-k-frequent-elements/
Difficulty: Medium
Pattern   : Hashing + Bucket Sort
Date      : 2026-12-16

Approach:
  1. Simple way: count frequencies, sort by frequency, take the top k -> O(n log n)
  2. Optimized: count how many times each number appears in a dict `count`
  3. Make `buckets`, a list of n + 1 empty lists, where index = frequency
  4. For each (num, freq) in count, put num into buckets[freq]
  5. Walk the buckets from the highest frequency down to 1
  6. Add numbers to `result`, and return as soon as result has k numbers

Time  : O(n)
Space : O(n)

Notes / Mistakes:
  - The maximum possible frequency is n, so the buckets list needs n + 1 slots
  - Walk from the back (high frequency first), and stop at index 1 (0 is unused)
  - Use sorted() in the tests, because the answer order does not matter
"""

class Solution:
    def topKFrequent(self, nums, k):
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)

        result = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result

        return result


if __name__ == "__main__":
    assert sorted(Solution().topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert Solution().topKFrequent([1], 1) == [1]
    assert Solution().topKFrequent([4, 4, 4, 5, 5, 6, 6, 6, 6], 1) == [6]
    print("All tests passed")