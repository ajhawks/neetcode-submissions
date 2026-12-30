# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new = ListNode(None, None)
        pointer = None
        if not head:
            return head
        new.val = head.val
        while head.next is not None:
            head = head.next
            new = ListNode(head.val, new)
        return new