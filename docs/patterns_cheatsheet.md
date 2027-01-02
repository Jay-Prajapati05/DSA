# 🧩 DSA Patterns Cheatsheet

Quick revision notes. For every pattern: **when to use it**, **the idea**, **a template**, and the solved problems from this repo.
Add a new pattern here after you learn one.

## ⚡ Quick Lookup: if the question says this, use this pattern

| The question says | Pattern |
|---|---|
| duplicate / "have I seen this before?" | Set |
| count / frequency / anagram | Frequency count (dict) |
| pair with a target sum in an unsorted array | Complement lookup |
| group items together | Group by key |
| "top k" / most frequent | Bucket sort by frequency |
| sorted array + pair / sum | Two pointers (both ends) |
| in-place change, keep the order | Read / Write pointers |
| palindrome / symmetry | Two pointers (both ends) |
| area or limit decided by the shorter side | Move the shorter side |
| merge two sorted arrays in-place | Fill from the back |
| triplets with a target sum | Sort + fix one + two pointers |
| maximum subarray sum | Kadane's Algorithm |
| "except self" / product of left and right | Prefix / Suffix |
| rotate an array in-place | Reversal trick |
| common prefix | Prefix shrinking |
| contiguous subarray of size k | Fixed sliding window |
| longest substring with a condition | Variable sliding window |
| does s2 contain a permutation / anagram of s1 | Fixed window + frequency comparison |
| sorted array + find an element / O(log n) required | Binary search |
| where should a value be inserted in a sorted array | Binary search, return left |
| find the biggest / smallest value that satisfies a condition (no array given) | Binary search on the answer |
---
| minimum or search in a rotated sorted array | Binary search, compare mid with right |
| find a target in a rotated sorted array | Binary search, find the sorted half |
| minimum speed / capacity / time so that a task is possible | Binary search on the answer (smallest valid) |
| reverse a linked list (or part of it) | Linked list: prev / curr / next |
| merge two sorted linked lists / build a list node by node | Linked list: dummy node |
## 1. Hashing

### 1.1 Set: "have I seen this before?"
- **When:** duplicate check
- **Idea:** store seen elements in a set, lookup is O(1)
- **Problems:** [Contains Duplicate](../01_arrays/easy/contains_duplicate.py)

```python
seen = set()
for x in nums:
    if x in seen:
        return True
    seen.add(x)
```

### 1.2 Frequency count (dict)
- **When:** you need to count characters or numbers
- **Idea:** `count[x] = count.get(x, 0) + 1`
- **Problems:** [Valid Anagram](../02_strings/easy/valid_anagram.py), [Top K Frequent Elements](../03_hashing/medium/top_k_frequent_elements.py)

```python
count = {}
for x in items:
    count[x] = count.get(x, 0) + 1
```

### 1.3 Complement lookup
- **When:** two numbers in an unsorted array must add up to a target
- **Idea:** store `value -> index` in a dict. Check "what do I need?" (`target - num`) first, then insert the current number
- **Problems:** [Two Sum](../03_hashing/easy/two_sum.py)

```python
seen = {}
for i, num in enumerate(nums):
    need = target - num
    if need in seen:
        return [seen[need], i]
    seen[num] = i
```

### 1.4 Group by key
- **When:** group items that share a common "signature"
- **Idea:** anagrams become the same string after sorting (`eat`, `tea` -> `aet`), so use it as the dict key
- **Problems:** [Group Anagrams](../03_hashing/medium/group_anagrams.py)

```python
groups = {}
for word in strs:
    key = "".join(sorted(word))
    groups.setdefault(key, []).append(word)
```

### 1.5 Bucket sort by frequency
- **When:** "top k frequent"
- **Idea:** list index = frequency. Walk from the highest index down and stop when you have k elements. O(n)
- **Problems:** [Top K Frequent Elements](../03_hashing/medium/top_k_frequent_elements.py)

```python
buckets = [[] for _ in range(len(nums) + 1)]
for num, freq in count.items():
    buckets[freq].append(num)
```

---

## 2. Arrays

### 2.1 One pass: track the minimum so far
- **When:** "buy first, sell later" type questions
- **Idea:** remember `min_price`, and at every price do `profit = max(profit, price - min_price)`
- **Problems:** [Best Time to Buy and Sell Stock](../01_arrays/easy/best_time_to_buy_and_sell_stock.py)

### 2.2 Kadane's Algorithm
- **When:** maximum sum of a contiguous subarray
- **Idea:** at every number you have two options: extend the previous subarray, or start a new one
- **Mistake to avoid:** do not start `best` at 0 (it fails when all numbers are negative)
- **Problems:** [Maximum Subarray](../01_arrays/medium/maximum_subarray.py)

```python
current = best = nums[0]
for num in nums[1:]:
    current = max(num, current + num)
    best = max(best, current)
```

### 2.3 Prefix / Suffix
- **When:** "product except self", or any left-side and right-side sum or product
- **Idea:** first pass stores the left products, second pass multiplies in the right products. Save into `result[i]` first, then multiply by `nums[i]`
- **Problems:** [Product of Array Except Self](../01_arrays/medium/product_of_array_except_self.py)

### 2.4 Reversal trick
- **When:** rotate an array in-place
- **Idea:** `k %= n`, reverse the whole array, reverse the first k, reverse the rest
- **Problems:** [Rotate Array](../01_arrays/medium/rotate_array.py)

---

## 3. Two Pointers

### 3.1 Read / Write pointers (same direction)
- **When:** change an array in-place and keep the order
- **Idea:** `read` looks at every element, `write` marks where the next kept element goes
- **Problems:** [Move Zeroes](../01_arrays/easy/move_zeroes.py), [Remove Duplicates from Sorted Array](../01_arrays/easy/remove_duplicates_from_sorted_array.py)

```python
write = 0
for read in range(len(nums)):
    if nums[read] != 0:                      # the "keep this one" condition
        nums[write], nums[read] = nums[read], nums[write]
        write += 1
```

### 3.2 Both ends (opposite direction)
- **When:** palindromes, pairs in a sorted array
- **Idea:** `left = 0`, `right = n - 1`, `while left < right`
- **Sorted sum rule:** sum too small -> `left += 1`, sum too big -> `right -= 1`
- **Problems:** [Valid Palindrome](../02_strings/easy/valid_palindrome.py), [Two Sum II](../04_two_pointers/medium/two_sum_ii_input_array_is_sorted.py), [Squares of a Sorted Array](../04_two_pointers/easy/squares_of_a_sorted_array.py)

### 3.3 Move the shorter side
- **When:** the area or limit is decided by the shorter side
- **Idea:** always move the pointer at the shorter line inward. Moving the taller one can never increase the area
- **Problems:** [Container With Most Water](../04_two_pointers/medium/container_with_most_water.py)

### 3.4 Fill the result from the back
- **When:** the biggest element is found first, or an in-place merge where filling from the front would overwrite data
- **Mistakes to avoid:** loop on `while j >= 0` (not `j > 0`), and check `i >= 0` before reading `nums1[i]`
- **Problems:** [Merge Sorted Array](../01_arrays/easy/merge_sorted_array.py), [Squares of a Sorted Array](../04_two_pointers/easy/squares_of_a_sorted_array.py)

```python
i, j, k = m - 1, n - 1, m + n - 1
while j >= 0:
    if i >= 0 and nums1[i] > nums2[j]:
        nums1[k] = nums1[i]
        i -= 1
    else:
        nums1[k] = nums2[j]
        j -= 1
    k -= 1
```

### 3.5 Sort + fix one + two pointers
- **When:** k-sum problems, triplets
- **Idea:** sort, fix one number, run the Two Sum II pattern on the rest, and skip duplicates
- **Problems:** [3Sum](../04_two_pointers/medium/3sum.py)

```python
nums.sort()
for i in range(len(nums) - 2):
    if i > 0 and nums[i] == nums[i - 1]:
        continue                              # skip duplicate values of i
    left, right = i + 1, len(nums) - 1
    while left < right:
        total = nums[i] + nums[left] + nums[right]
        # total == 0: save it, move both pointers, skip repeated values
        # total < 0: left += 1   |   total > 0: right -= 1
```

---

## 4. Strings

### 4.1 Prefix shrinking
- **When:** longest common prefix
- **Idea:** take the first word as the prefix, and while a word does not start with it, drop the last character of the prefix
- **Problems:** [Longest Common Prefix](../02_strings/easy/longest_common_prefix.py)

```python
prefix = strs[0]
for word in strs[1:]:
    while not word.startswith(prefix):
        prefix = prefix[:-1]
```

---

## 5. Sliding Window

### 5.1 Fixed size
- **When:** a subarray of exactly size `k`
- **Idea:** add the new element, remove the old one (`nums[i - k]`)
- **Problems:** [Maximum Average Subarray I](../05_sliding_window/easy/maximum_average_subarray_i.py)

```python
window_sum = sum(nums[:k])
best = window_sum
for i in range(k, len(nums)):
    window_sum += nums[i] - nums[i - k]
    best = max(best, window_sum)
```

### 5.2 Variable size (with a set)
- **When:** longest substring that satisfies a condition (for example, no repeats)
- **Idea:** expand with `right`, and when the condition breaks, shrink with `left` (use `while`, not `if`)
- **Problems:** [Longest Substring Without Repeating Characters](../05_sliding_window/medium/longest_substring_without_repeating_characters.py)

```python
seen = set()
left = 0
for right in range(len(s)):
    while s[right] in seen:
        seen.remove(s[left])
        left += 1
    seen.add(s[right])
    best = max(best, right - left + 1)
```

### 5.3 Variable size (with a sum)
- **When:** shortest subarray whose sum is at least a target (all numbers positive)
- **Idea:** expand with `right`, and while the sum is big enough, record the length and shrink with `left`
- **Problems:** [Minimum Size Subarray Sum](../05_sliding_window/medium/minimum_size_subarray_sum.py)

```python
left = 0
window_sum = 0
best = float("inf")
for right in range(len(nums)):
    window_sum += nums[right]
    while window_sum >= target:
        best = min(best, right - left + 1)
        window_sum -= nums[left]
        left += 1
```

### 5.4 Fixed size window + frequency comparison
- **When:** does a string contain a permutation / anagram of another string?
- **Idea:** slide a window of size `len(s1)` over `s2`, keep letter counts of the window, and compare them with the counts of `s1`
- **Problems:** [Permutation in String](../05_sliding_window/medium/permutation_in_string.py)

```python
s1_count = [0] * 26
window = [0] * 26

for i in range(len(s1), len(s2)):
    window[ord(s2[i]) - ord("a")] += 1
    window[ord(s2[i - len(s1)]) - ord("a")] -= 1
    if s1_count == window:
        return True
```

---

## 6. Binary Search

### 6.1 Classic binary search
- **When:** the array is sorted and you must find an element in O(log n)
- **Idea:** check the middle, then throw away the half that cannot contain the target
- **Mistakes to avoid:** use `left <= right`, and move to `mid + 1` or `mid - 1` (never `mid`)
- **Problems:** [Binary Search](../06_binary_search/easy/binary_search.py)

```python
left, right = 0, len(nums) - 1
while left <= right:
    mid = left + (right - left) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
return -1
```

### 6.2 Insert position (return `left`)
- **When:** find where a value should be inserted in a sorted array
- **Idea:** run the classic binary search; if the target is not found, `left` is the insert position after the loop ends
- **Problems:** [Search Insert Position](../06_binary_search/easy/search_insert_position.py)

```python
left, right = 0, len(nums) - 1
while left <= right:
    mid = left + (right - left) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
return left
```
### 6.3 Binary search on the answer
- **When:** there is no array to search, but the answer lies in a range and a yes/no check flips from True to False (or the other way) at some point
- **Idea:** binary search over the range of possible answers. When the check passes, save the answer and search for a better one; when it fails, shrink the other side
- **Mistake to avoid:** save `answer` only when the check passes, and keep moving on
- **Problems:** [Sqrt(x)](../06_binary_search/easy/sqrtx.py)

```python
left, right = 0, x
answer = 0
while left <= right:
    mid = left + (right - left) // 2
    if mid * mid <= x:        # the check: is mid a valid answer?
        answer = mid
        left = mid + 1        # look for a bigger valid answer
    else:
        right = mid - 1
return answer
```

### 6.4 Rotated sorted array (compare mid with right)
- **When:** a sorted array was rotated, and you need its minimum (or a search) in O(log n)
- **Idea:** at every step one half is sorted. Compare `nums[mid]` with `nums[right]` to know which half holds the drop point
- **Mistakes to avoid:** use `while left < right` and `right = mid` (mid itself may be the answer); compare with `nums[right]`, not `nums[left]`
- **Problems:** [Find Minimum in Rotated Sorted Array](../06_binary_search/medium/find_minimum_in_rotated_sorted_array.py)

```python
left, right = 0, len(nums) - 1
while left < right:
    mid = left + (right - left) // 2
    if nums[mid] > nums[right]:
        left = mid + 1        # drop point is on the right
    else:
        right = mid           # minimum is at mid or on the left
return nums[left]
```

### 6.5 Search in a rotated sorted array (find the sorted half)
- **When:** find a target in a sorted array that was rotated
- **Idea:** around `mid`, one half is always sorted. Find that half, then check whether the target lies inside its range and discard the other half
- **Mistakes to avoid:** use `nums[left] <= nums[mid]` (with `=`), and keep the range check strict on the mid side
- **Problems:** [Search in Rotated Sorted Array](../06_binary_search/medium/search_in_rotated_sorted_array.py)

```python
left, right = 0, len(nums) - 1
while left <= right:
    mid = left + (right - left) // 2
    if nums[mid] == target:
        return mid
    if nums[left] <= nums[mid]:               # left half is sorted
        if nums[left] <= target < nums[mid]:
            right = mid - 1
        else:
            left = mid + 1
    else:                                     # right half is sorted
        if nums[mid] < target <= nums[right]:
            left = mid + 1
        else:
            right = mid - 1
return -1
```

### 6.6 Binary search on the answer (smallest valid value)
- **When:** find the minimum speed, capacity, or time that makes a task possible (a bigger value never makes it harder)
- **Idea:** binary search over the range of possible answers. If a value works, save it and try a smaller one; if not, go bigger
- **Difference from 6.3:** there we searched for the biggest valid value (move `left`); here we search for the smallest valid value (move `right`)
- **Problems:** [Koko Eating Bananas](../06_binary_search/medium/koko_eating_bananas.py)

```python
left, right = 1, max(piles)
answer = right
while left <= right:
    mid = left + (right - left) // 2
    hours = sum((pile + mid - 1) // mid for pile in piles)
    if hours <= h:            # mid is fast enough
        answer = mid
        right = mid - 1       # try a smaller speed
    else:
        left = mid + 1
return answer
```

---

## 7. Linked List

### 7.1 Reverse a linked list (prev / curr / next)
- **When:** reverse a linked list, or any part of it
- **Idea:** flip the arrows one by one in place using three pointers. Save `curr.next` before changing it
- **Mistakes to avoid:** forgetting to save the next node first, and returning `curr` instead of `prev`
- **Problems:** [Reverse Linked List](../07_linked_list/easy/reverse_linked_list.py)

```python
prev = None
curr = head
while curr:
    next_node = curr.next    # save the next node
    curr.next = prev         # flip the arrow
    prev = curr              # move prev forward
    curr = next_node         # move curr forward
return prev
```

### 7.2 Dummy node (build or merge a list)
- **When:** you build a new list node by node, or merge lists, and the head is not known in advance
- **Idea:** start with a fake `dummy` node and a `tail` pointer. Attach nodes with `tail.next`, move `tail` forward, and return `dummy.next`
- **Mistakes to avoid:** returning `dummy` instead of `dummy.next`, forgetting `tail = tail.next`, and forgetting to attach the leftover nodes
- **Problems:** [Merge Two Sorted Lists](../07_linked_list/easy/merge_two_sorted_lists.py)

```python
dummy = ListNode()
tail = dummy
while list1 and list2:
    if list1.val <= list2.val:
        tail.next = list1
        list1 = list1.next
    else:
        tail.next = list2
        list2 = list2.next
    tail = tail.next
tail.next = list1 if list1 else list2
return dummy.next
```
---

## 📅 Day-wise Summary

| Day | Problems | Pattern |
|---|---|---|
| 1 | Contains Duplicate, Best Time to Buy and Sell Stock | Set, One pass |
| 2 | Move Zeroes, Maximum Subarray | Read/Write pointers, Kadane's |
| 3 | Merge Sorted Array, Product of Array Except Self | Fill from the back, Prefix/Suffix |
| 4 | Remove Duplicates from Sorted Array, Rotate Array | Read/Write pointers, Reversal trick |
| 5 | Valid Anagram, Two Sum | Frequency count, Complement lookup |
| 6 | Valid Palindrome, Group Anagrams | Both ends, Group by key |
| 7 | Longest Common Prefix, Top K Frequent Elements | Prefix shrinking, Bucket sort |
| 8 | Squares of a Sorted Array, Two Sum II | Both ends, Fill from the back |
| 9 | Container With Most Water, 3Sum | Move the shorter side, Sort + fix one |
| 10 | Maximum Average Subarray I, Longest Substring Without Repeating Characters | Fixed window, Variable window |
| 11 | Minimum Size Subarray Sum | Variable window (sum) |
| 12 | Permutation in String | Fixed window + frequency count |
| 13 | Binary Search | Classic binary search |
| 14 | Search Insert Position | Binary search (insert position) |
| 15 | Sqrt(x) | Binary search on the answer |
| 16 | Find Minimum in Rotated Sorted Array | Binary search on a rotated array |
| 17 | Search in Rotated Sorted Array | Binary search, find the sorted half |
| 18 | Koko Eating Bananas | Binary search on the answer (smallest valid) |
| 19 | Reverse Linked List | Linked list pointer reversal |
| 20 | Merge Two Sorted Lists | Linked list dummy node |