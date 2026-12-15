# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def getKth(self, k, head):
        while head and k > 1:
            head = head.next
            k -= 1
        return head

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()
        prev_tail = dummy

        while True:
            # get kth node
            kth = self.getKth(k, head)

            # if enough node
            if kth:
                kth = kth.next
                next_prev_tail = head
                cur_head = kth
                for i in range(k):
                    temp = head.next
                    head.next = cur_head
                    cur_head = head
                    head = temp
                prev_tail.next = cur_head
                prev_tail = next_prev_tail
                head = kth
            # if not enough node, break loop
            else:
                break
        
        return dummy.next