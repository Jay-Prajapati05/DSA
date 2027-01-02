"""
Problem   : Merge Two Sorted Lists
Platform  : LeetCode #21
Link      : https://leetcode.com/problems/merge-two-sorted-lists/
Difficulty: Easy
Pattern   : Linked List (dummy node + two pointers)
Date      : 2027-01-02

Approach:
  1. Brute force: copy all values into an array, sort it, build a new list
     -> extra space, and it ignores that the lists are already sorted
  2. Optimized: compare the front nodes of both lists and attach the smaller one
  3. Create a `dummy` node and a `tail` pointer that starts at dummy
     (the dummy removes the special case for the first node)
  4. While both lists have nodes:
     - if list1.val <= list2.val: tail.next = list1, list1 = list1.next
     - else: tail.next = list2, list2 = list2.next
     - tail = tail.next
  5. When one list ends, attach the rest of the other one: tail.next = list1 or list2
     (the rest is already sorted)
  6. Return dummy.next (the real head)

Time  : O(n + m)
Space : O(1)   (existing nodes are reused, only the dummy is new)

Notes / Mistakes:
  - Return dummy.next, not dummy
  - Do not forget to move `tail = tail.next` after every attach
  - Do not forget to attach the leftover nodes after the loop
  - On LeetCode, ListNode is already given. Submit only `class Solution`.
    ListNode, build_list and to_list below are only for testing in VS Code
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1, list2):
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


def build_list(values):
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def to_list(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


if __name__ == "__main__":
    merged = Solution().mergeTwoLists(build_list([1, 2, 4]), build_list([1, 3, 4]))
    assert to_list(merged) == [1, 1, 2, 3, 4, 4]

    merged = Solution().mergeTwoLists(build_list([]), build_list([]))
    assert to_list(merged) == []

    merged = Solution().mergeTwoLists(build_list([]), build_list([0]))
    assert to_list(merged) == [0]

    merged = Solution().mergeTwoLists(build_list([5]), build_list([1, 2, 3]))
    assert to_list(merged) == [1, 2, 3, 5]

    merged = Solution().mergeTwoLists(build_list([1, 2, 3]), build_list([4, 5]))
    assert to_list(merged) == [1, 2, 3, 4, 5]

    print("All tests passed")