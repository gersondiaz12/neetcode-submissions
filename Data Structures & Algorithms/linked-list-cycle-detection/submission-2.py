# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head: return False

        left, right = head, head.next
        res = False

        while right and right.next:
            if left == right:
                res = True
                break
            left = left.next
            right = right.next.next
        
        return res