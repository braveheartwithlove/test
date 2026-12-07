148. Sort List

Given the head of a linked list, return the list after sorting it in ascending order.

Example 1:
Input: head = [4,2,1,3]
Output: [1,2,3,4]
Example 2:
Input: head = [-1,5,3,4,0]
Output: [-1,0,3,4,5]
Example 3:
Input: head = []
Output: []
 
 
 class Solution:

    def sortLists(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def sort(unsorted_head):
            h = unsorted_head
            if not h or not h.next: return h

            #segement into 2 parts
            slow, fast = h, h.next
            while fast and fast.next:
                slow, fast = slow.next, fast.next.next

            unsorted_l, unsorted_r = h, slow.next
            slow.next = None  #break two lists

            #sort both left and right linked lists
            sorted_l, sorted_r = sort(unsorted_l), sort(unsorted_r)

            #merge two sorted lists
            return self.mergeTwoLists(sorted_l, sorted_r)

        return sort(head)

    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        d = ListNode()
        cur = d

        while list1 and list2:
            if list1.val < list2.val:
                cur.next = list1
                cur = list1
                list1 = list1.next
            else:
                cur.next = list2
                cur = list2
                list2 = list2.next

        cur.next = list1 if list1 else list2

        return d.next

# Time Complexity: O(n)
# Space Complexity: O(1)
