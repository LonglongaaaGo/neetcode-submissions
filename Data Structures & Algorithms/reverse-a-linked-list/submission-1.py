# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode(val=-1)
        p = head

        while p is not None:
            next_node = p.next

            p.next = dummy.next
            dummy.next = p

            p = next_node


        return dummy.next


        
