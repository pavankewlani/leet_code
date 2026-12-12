class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        temp = ListNode(0, head)
        prev = temp
        curr = head

        while curr is not None:
            if curr.next is not None and curr.val == curr.next.val:
                dup_val = curr.val
                curr = curr.next.next
                while curr is not None and curr.val == dup_val:
                    curr = curr.next
                prev.next = curr
            else:
                prev = curr
                curr = curr.next

        return temp.next