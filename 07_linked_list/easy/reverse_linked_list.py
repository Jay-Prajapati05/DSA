"""
Problem   : Reverse Linked List
Platform  : LeetCode #206
Link      : https://leetcode.com/problems/reverse-linked-list/
Difficulty: Easy
Pattern   : Linked List (reverse with prev / curr / next)
Date      : 2026-12-31

Approach:
  1. Brute force: copy all values into a list, reverse it, build a new linked list
     -> O(n) extra space
  2. Optimized: reverse the arrows in place with three pointers
  3. prev = None, curr = head
  4. While curr is not None:
     - next_node = curr.next   (save the next node first, or the list is lost)
     - curr.next = prev        (flip the arrow)
     - prev = curr             (move prev one step forward)
     - curr = next_node        (move curr one step forward)
  5. When the loop ends, curr is None and prev is the new head, so return prev

Time  : O(n)
Space : O(1)

Notes / Mistakes:
  - Save curr.next BEFORE changing it, otherwise the rest of the list is lost
  - Return prev, not curr (curr is None at the end)
  - An empty list works without a special case: the loop never runs and prev is None
  - On LeetCode, ListNode is already given. Submit only `class Solution`.
    ListNode, build_list and to_list below are only for testing in VS Code
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head):
        prev = None
        curr = head

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        return prev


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
    assert to_list(Solution().reverseList(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(Solution().reverseList(build_list([1, 2]))) == [2, 1]
    assert to_list(Solution().reverseList(build_list([7]))) == [7]
    assert to_list(Solution().reverseList(build_list([]))) == []
    print("All tests passed")