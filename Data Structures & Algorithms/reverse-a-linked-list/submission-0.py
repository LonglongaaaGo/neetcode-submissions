# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        p = ListNode(val=-1)
        pre = ListNode(val=-1)
        tmp = ListNode(val=-1)

        p = head

        while p is not None:
            if pre.next is not None:
                tmp = p
                p = p.next
                tmp.next = pre.next
                pre.next = tmp
            else:
                pre.next = p
                p = p.next
                pre.next.next = None

        return pre.next


        
