# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        cur = head
        prev = None
        while cur:
            cur.prev = prev
            prev = cur
            cur = cur.next
        left = prev
        right = head
        while left and right:
            if left.val != right.val:
                return False
            left = left.prev
            right = right.next
        return True