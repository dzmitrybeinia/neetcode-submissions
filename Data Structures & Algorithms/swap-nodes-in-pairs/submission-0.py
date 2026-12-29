# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        arr = []
        cur = head
        while cur:
            arr.append(cur.val)
            cur = cur.next
        i = 0
        dummy = ListNode(-1)
        cur = dummy
        while i < len(arr) - 1:
            first = arr[i]
            second = arr[i + 1]
            cur.next = ListNode(second)
            cur = cur.next
            cur.next = ListNode(first)
            cur = cur.next
            i += 2 
        if i != len(arr):
            cur.next = ListNode(arr[i])
        return dummy.next