# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head: return None
        if not head.next and n==1: return None

        dummy = ListNode(-1)
        dummy.next = head
        p = dummy
        fast, slow = head,head
        for i in range(n-1):
            fast = fast.next

        while fast.next:
            p = p.next
            slow = slow.next
            fast = fast.next

        p.next = slow.next
        slow.next = None
        del slow
        return dummy.next



        