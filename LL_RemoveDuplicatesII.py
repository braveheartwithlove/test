82. Remove Duplicates from Sorted List II
You are given the head of a sorted linked list.

Delete all nodes that have duplicate numbers, leaving only distinct numbers from the original list.

Return the linked list sorted as well.


Example 1:


Input: head = [1,2,3,3,4,4,5]
Output: [1,2,5]
Example 2:


Input: head = [1,1,1,2,3]
Output: [2,3]

from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

#https://www.youtube.com/watch?v=_s0-r67USQY&list=PLKYEe2WisBTF21RGRtZfGGolpHmca_d3N&index=10
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Dummy node handles edge cases where the head itself is a duplicate
        dummy = ListNode()
        dummy.next = head

        new_list = dummy
        curr = dummy.next

        while curr:
            dup = False
            # Move curr forward until it reaches the last node of a duplicate sequence
            while curr.next and curr.val == curr.next.val:
                curr = curr.next
                dup = True
                
            # 2 cases: if no dup
            if not dup:
                new_list.next = curr
                new_list = curr

            curr = curr.next

        if dup: new_list.next = None #cornor case of dup at the end
        return dummy.next
         c
D -> 1 1 2 3 3 4 4 5
         l
         
D -> 1 1 2 3 3 4 4 5 5
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Dummy node handles edge cases where the head itself is a duplicate
        dummy = ListNode(0, head)
        prev = dummy
        curr = head

        while curr:
            # Move curr forward until it reaches the last node of a duplicate sequence
            while curr.next and curr.val == curr.next.val:
                curr = curr.next

            # If prev.next is still curr, no duplicates were found for this value
            if prev.next == curr:
                prev = curr
            else:
                # Duplicates were found; bypass the entire duplicate block
                prev.next = curr.next

            curr = curr.next

        return dummy.next
