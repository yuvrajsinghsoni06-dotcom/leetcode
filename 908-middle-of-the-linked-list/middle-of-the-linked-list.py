# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        arr = []
        curr = head
        while curr:
            arr.append(curr.val)
            curr = curr.next

        mid = len(arr) // 2

        dummy = ListNode(0)
        tail = dummy

        for val in arr[mid:]:
            tail.next = ListNode(val)
            tail = tail.next

        return dummy.next
            