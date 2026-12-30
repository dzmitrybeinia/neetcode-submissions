# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode(-1)
        cur = head
        remaining = 0
        while l1 and l2:
            sum = l1.val + l2.val + remaining
            if sum > 9:
                remaining = sum // 10
                sum = sum % 10
            else:
                remaining = 0
            cur.next = ListNode(sum)
            l1 = l1.next
            l2 = l2.next
            cur = cur.next
        while l1:
            sum = l1.val + remaining
            if sum > 9:
                remaining = sum // 10
                sum = sum % 10
            else:
                remaining = 0
            cur.next = ListNode(sum)
            l1 = l1.next
            cur = cur.next
        while l2:
            sum = l2.val + remaining
            if sum > 9:
                remaining = sum // 10
                sum = sum % 10
            else:
                remaining = 0
            cur.next = ListNode(sum)
            l2= l2.next
            cur = cur.next
        if remaining > 0:
            cur.next = ListNode(remaining)
        return head.next
