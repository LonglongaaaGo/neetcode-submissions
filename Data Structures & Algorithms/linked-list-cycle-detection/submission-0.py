# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        pre = ListNode(-1)
        p = head
        pre.next = p

        while p:
            if pre == p: return True
            pre = pre.next
            p = p.next
            if p:
                p = p.next

        return False


