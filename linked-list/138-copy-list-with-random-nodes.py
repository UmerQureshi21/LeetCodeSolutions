from typing import Optional
from utils import listToLinkedList, printLinkedList


# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodes = {}
        curr = head
        dummy = Node(0)
        while curr:
            nodes[curr] = Node(curr.val)
            if len(nodes) == 1:
                dummy.next = nodes[curr]
            curr = curr.next
        nodes[None] = None
        # new head is dummy.next
        curr2 = head
        while curr2 and curr2.next:
            new_node: Node = nodes[curr2]
            new_node.next = nodes[curr2.next]
            new_node.random = nodes[curr2.random]
            curr2 = curr2.next
        if curr2:
            new_node: Node = nodes[curr2]
            new_node.next = None
            new_node.random = nodes[curr2.random]
        return dummy.next        
            

        
        
s = Solution()
        