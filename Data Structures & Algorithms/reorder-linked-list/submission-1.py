# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next

        # find middle using slow and fast pointers
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # disconnect two halves
        secondStart = slow.next
        prev = slow.next = None

        # reverse second half
        while secondStart:
            nxt = secondStart.next
            secondStart.next = prev
            prev = secondStart
            secondStart = nxt

        # merge two halves alternately
        firstStart, secondStart = head, prev
        while secondStart:
            tmp1, tmp2 = firstStart.next, secondStart.next
            firstStart.next = secondStart
            secondStart.next = tmp1
            firstStart, secondStart = tmp1, tmp2
        
            

