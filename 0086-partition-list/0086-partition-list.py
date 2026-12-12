# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def partition(self, head, x):
        """
        :type head: Optional[ListNode]
        :type x: int
        :rtype: Optional[ListNode]
        """
        less_head = ListNode(0)
        ge_head = ListNode(0)
        less_tail = less_head
        ge_tail = ge_head
        curr = head
        while curr is not None:
            if curr.val < x:
                less_tail.next = curr
                less_tail = curr
            else:
                ge_tail.next = curr
                ge_tail = curr
            curr = curr.next
        ge_tail.next = None
        less_tail.next = ge_head.next
        return less_head.next