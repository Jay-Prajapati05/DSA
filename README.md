# 🧠 DSA Practice in Python

A collection of Data Structures & Algorithms solutions in Python, organized topic-wise for fast revision.
Every solution includes the approach, time/space complexity, and notes on mistakes.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-In%20Progress-green)

## 🎯 Goal

- Practice DSA **daily** and build problem-solving consistency
- Maintain a clean, searchable repository for **quick revision**
- Prepare for technical interviews

## 📁 Repository Structure

```
DSA/
├── README.md
├── new.py                      # helper to create a new solution file
├── templates/
│   └── solution_template.py
├── docs/
│   └── patterns_cheatsheet.md
├── 01_arrays/        (easy | medium | hard)
├── 02_strings/
├── 03_hashing/
├── 04_two_pointers/
├── 05_sliding_window/
├── 06_binary_search/
├── 07_linked_list/
├── 08_stack_queue/
├── 09_recursion_backtracking/
├── 10_trees/
├── 11_heap/
├── 12_graphs/
├── 13_dynamic_programming/
├── 14_greedy/
└── 15_misc/
```

Each topic folder is split into `easy/`, `medium/` and `hard/`.

## 📝 Solution Format

Every file starts with a header describing the problem, approach and complexity:

```python
"""
Problem   : Two Sum
Platform  : LeetCode #1
Difficulty: Easy
Pattern   : Hashing (dict)

Approach:
  - Store value -> index in a dict
  - For each number, check if (target - num) already exists

Time  : O(n)
Space : O(n)

Notes / Mistakes:
  - Check first, then insert, otherwise the same element can be reused
"""
```

## ▶️ How to Run

```bash
python 03_hashing/easy/two_sum.py
```

Each file contains simple `assert` test cases at the bottom.

## ➕ Add a New Problem

```bash
python new.py <topic> <level> <problem_name>

# example
python new.py hashing easy two_sum
```

## 📊 Progress

| Topic | Easy | Medium | Hard | Total |
|-------|:----:|:------:|:----:|:-----:|
| Arrays | 5 | 3 | 0 | 8 |
| Strings | 3 | 0 | 0 | 3 |
| Hashing | 1 | 2 | 0 | 3 |
| Two Pointers | 1 | 3 | 0 | 4 |
| Sliding Window | 1 | 3 | 0 | 4 |
| Binary Search | 3 | 3 | 0 | 6 |
| Linked List | 2 | 0 | 0 | 2 |
| Stack / Queue | 0 | 0 | 0 | 0 |
| Recursion / Backtracking | 0 | 0 | 0 | 0 |
| Trees | 0 | 0 | 0 | 0 |
| Heap | 0 | 0 | 0 | 0 |
| Graphs | 0 | 0 | 0 | 0 |
| Dynamic Programming | 0 | 0 | 0 | 0 |
| Greedy | 0 | 0 | 0 | 0 |
| **Total** | **16** | **14** | **0** | **30** |

## 📚 Problem Index

| # | Problem | Platform | Difficulty | Pattern | Date |
|---|---------|----------|:----------:|---------|------|
| 1 | [Contains Duplicate](01_arrays/easy/contains_duplicate.py) | LeetCode #217 | Easy | Hashing | 2026-12-10 |
| 2 | [Best Time to Buy and Sell Stock](01_arrays/easy/best_time_to_buy_and_sell_stock.py) | LeetCode #121 | Easy | One Pass | 2026-12-10 |
| 3 | [Move Zeroes](01_arrays/easy/move_zeroes.py) | LeetCode #283 | Easy | Two Pointers | 2026-12-11 |
| 4 | [Maximum Subarray](01_arrays/medium/maximum_subarray.py) | LeetCode #53 | Medium | Kadane's | 2026-12-11 |
| 5 | [Merge Sorted Array](01_arrays/easy/merge_sorted_array.py) | LeetCode #88 | Easy | Two Pointers | 2026-12-12 |
| 6 | [Product of Array Except Self](01_arrays/medium/product_of_array_except_self.py) | LeetCode #238 | Medium | Prefix / Suffix | 2026-12-12 |
| 7 | [Remove Duplicates from Sorted Array](01_arrays/easy/remove_duplicates_from_sorted_array.py) | LeetCode #26 | Easy | Two Pointers | 2026-12-13 |
| 8 | [Rotate Array](01_arrays/medium/rotate_array.py) | LeetCode #189 | Medium | Array Reversal | 2026-12-13 |
| 9 | [Valid Anagram](02_strings/easy/valid_anagram.py) | LeetCode #242 | Easy | Hashing | 2026-12-14 |
| 10 | [Two Sum](03_hashing/easy/two_sum.py) | LeetCode #1 | Easy | Hashing | 2026-12-14 |
| 11 | [Valid Palindrome](02_strings/easy/valid_palindrome.py) | LeetCode #125 | Easy | Two Pointers | 2026-12-15 |
| 12 | [Group Anagrams](03_hashing/medium/group_anagrams.py) | LeetCode #49 | Medium | Hashing | 2026-12-15 |
| 13 | [Longest Common Prefix](02_strings/easy/longest_common_prefix.py) | LeetCode #14 | Easy | Prefix Shrinking | 2026-12-16 |
| 14 | [Top K Frequent Elements](03_hashing/medium/top_k_frequent_elements.py) | LeetCode #347 | Medium | Hashing + Bucket Sort | 2026-12-16 |
| 15 | [Squares of a Sorted Array](04_two_pointers/easy/squares_of_a_sorted_array.py) | LeetCode #977 | Easy | Two Pointers | 2026-12-17 |
| 16 | [Two Sum II - Input Array Is Sorted](04_two_pointers/medium/two_sum_ii_input_array_is_sorted.py) | LeetCode #167 | Medium | Two Pointers | 2026-12-17 |
| 17 | [Container With Most Water](04_two_pointers/medium/container_with_most_water.py) | LeetCode #11 | Medium | Two Pointers | 2026-12-18 |
| 18 | [3Sum](04_two_pointers/medium/3sum.py) | LeetCode #15 | Medium | Sort + Two Pointers | 2026-12-18 |
| 19 | [Maximum Average Subarray I](05_sliding_window/easy/maximum_average_subarray_i.py) | LeetCode #643 | Easy | Sliding Window | 2026-12-19 |
| 20 | [Longest Substring Without Repeating Characters](05_sliding_window/medium/longest_substring_without_repeating_characters.py) | LeetCode #3 | Medium | Sliding Window + Set | 2026-12-19 |
| 21 | [Minimum Size Subarray Sum](05_sliding_window/medium/minimum_size_subarray_sum.py) | LeetCode #209 | Medium | Sliding Window (Sum) | 2026-12-22 |
| 22 | [Permutation in String](05_sliding_window/medium/permutation_in_string.py) | LeetCode #567 | Medium | Sliding Window + Hashing | 2026-12-23 |
| 23 | [Binary Search](06_binary_search/easy/binary_search.py) | LeetCode #704 | Easy | Binary Search | 2026-12-24 |
| 24 | [Search Insert Position](06_binary_search/easy/search_insert_position.py) | LeetCode #35 | Easy | Binary Search | 2026-12-25 |
| 25 | [Sqrt(x)](06_binary_search/easy/sqrtx.py) | LeetCode #69 | Easy | Binary Search on Answer | 2026-12-26 |
| 26 | [Find Minimum in Rotated Sorted Array](06_binary_search/medium/find_minimum_in_rotated_sorted_array.py) | LeetCode #153 | Medium | Binary Search (Rotated Array) | 2026-12-27 |
| 27 | [Search in Rotated Sorted Array](06_binary_search/medium/search_in_rotated_sorted_array.py) | LeetCode #33 | Medium | Binary Search (Rotated Array) | 2026-12-29 |
| 28 | [Koko Eating Bananas](06_binary_search/medium/koko_eating_bananas.py) | LeetCode #875 | Medium | Binary Search on Answer | 2026-12-30 |
| 29 | [Reverse Linked List](07_linked_list/easy/reverse_linked_list.py) | LeetCode #206 | Easy | Linked List (Pointer Reversal) | 2026-12-31 |
| 30 | [Merge Two Sorted Lists](07_linked_list/easy/merge_two_sorted_lists.py) | LeetCode #21 | Easy | Linked List (Dummy Node) | 2027-01-02 |

## 🗺️ Roadmap
- [x] Week 1: Arrays
- [x] Week 2: Strings + Hashing
- [x] Week 3: Two Pointers + Sliding Window
- [x] Week 4: Binary Search
- [ ] Week 5: Linked List
- [ ] Week 6: Stack + Queue
- [ ] Week 7: Recursion + Backtracking
- [ ] Week 8: Trees
- [ ] Week 9: Heap + Greedy
- [ ] Week 10: Graphs
- [ ] Week 11-12: Dynamic Programming
- [ ] Week 13+: Revision + mock interviews

## 🔁 Revision Strategy

Tricky problems are noted in the "Notes / Mistakes" section of their file header.
Every weekend, 3 of them are re-solved from scratch without looking at the solution.

## 🧾 Commit Convention

```
feat(hashing): add two_sum solution
refactor(strings): optimize valid_anagram to O(n)
docs: update README progress table
```

## 👤 Author

**Jay Prajapati**
- GitHub: https://github.com/Jay-Prajapati05
- LinkedIn: www.linkedin.com/in/jay-prajapati-022007433

⭐ If you find this repo useful, consider giving it a star!