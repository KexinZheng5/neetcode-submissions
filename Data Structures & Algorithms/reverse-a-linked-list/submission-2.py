# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# recursion
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverseNode(h):
            if not h or not h.next:
                return h

            newHead = reverseNode(h.next)
            h.next.next = h
            h.next = None
            return newHead
        
        return reverseNode(head)