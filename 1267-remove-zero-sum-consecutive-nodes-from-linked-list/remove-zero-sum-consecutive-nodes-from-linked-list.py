class Solution:
    def removeZeroSumSublists(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        prefix = 0
        seen = {0: dummy}

        curr = head
        while curr:
            prefix += curr.val
            seen[prefix] = curr
            curr = curr.next

        prefix = 0
        curr = dummy
        while curr:
            prefix += curr.val
            curr.next = seen[prefix].next
            curr = curr.next

        return dummy.next