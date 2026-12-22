# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0,head)
        prev =dummy

        while prev.next and prev.next.next:
            first = prev.next
            sec = prev.next.next

            prev.next = sec
            first.next = sec.next
            sec.next = first

            prev = first

        return dummy.next


            
        