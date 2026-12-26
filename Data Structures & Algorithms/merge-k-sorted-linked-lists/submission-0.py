# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        n = len(lists)
        if n == 0: return None
        if n == 1: return lists[0]
        left, right = 0, n-1
        
        node = self.split(lists, left, right)

        return node
    
    def split(self,lists, left, right):
        if left == right: return lists[left]
        
        mid = (left+right)//2
        leftnode = self.split(lists,left,mid)
        rightnode = self.split(lists,mid+1,right)

        mege_node = self.merge_2(leftnode, rightnode)

        return mege_node




    def merge_2(self,list1, list2):
        if list1 is None: return list2
        if list2 is None: return list1

        p1 = list1
        p2 = list2
        dummy = ListNode(-1)
        p = dummy
        while p1 and p2:
            if p1.val < p2.val:
                p.next = p1
                p1 = p1.next
            else:
                p.next = p2
                p2 = p2.next
            p = p.next
        
        p.next = p1 if p1 else p2

        return dummy.next


            





        








        