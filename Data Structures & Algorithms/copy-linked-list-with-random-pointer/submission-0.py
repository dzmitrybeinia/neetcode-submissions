"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        return self.createCopies(head, {})
        
    def createCopies(self, cur: 'Optional[Node]', copies: Dict) -> Node:
        if cur in copies:
            return copies[cur]
        if not cur:
            return None
        val = cur.val
        newCopy = Node(val)
        copies[cur] = newCopy
        newCopy.next = self.createCopies(cur.next, copies)
        newCopy.random = self.createCopies(cur.random, copies)
        return newCopy
