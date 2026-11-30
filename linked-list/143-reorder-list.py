# Definition for singly-linked list.
from typing import List

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reorderListMine(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        length = 0
        rev = None
        curr = head
        while curr:
            rev = ListNode(curr.val, rev)
            curr = curr.next
            length += 1

        curr = head
        tail = rev
        count = 0          # one counter: nodes placed so far
        last_tail = None   # the last rev node we placed

        while count != length and count + 1 != length:
            next = curr.next
            curr.next = tail
            next_tail = tail.next
            tail.next = next
            last_tail = tail   # remember it before moving on
            curr = next
            tail = next_tail
            count += 2         # each pass places two nodes

        if count == length:        # even: every node is placed, end after the last rev node
            last_tail.next = None
        else:                      # odd: curr is the one leftover node, end after it
            curr.next = None
            
        return head
    
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        
        fast = head
        slow = head
        odd = None
        
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        if fast:
            odd = True
            print("list is odd")
        else:
            odd = False
            print("list is even")
        #slow is now the head of the second half of the list,
        #so we have to reverse this part
        #reversed half < normnal half
        
        rev = None
        temp = slow
        
        while temp:
            next = temp.next
            temp.next = rev
            rev = temp
            temp = next
        # rev is now the starting of the reversed half, now merge these two
                
        dummy = ListNode()
        curr = dummy
        normal = head
        append_rev = False
        if odd:
            while rev.next:
                if append_rev:
                    curr.next = rev
                    rev = rev.next
                    append_rev = False
                else:
                    curr.next = normal
                    normal = normal.next
                    append_rev = True
                curr = curr.next
            head = dummy.next
        else:
            while rev:
                if append_rev:
                    curr.next = rev
                    rev = rev.next
                    append_rev = False
                else:
                    curr.next = normal
                    normal = normal.next
                    append_rev = True
                curr = curr.next
            head = dummy.next        
        return head
    
    
    def optimal(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        slow = head
        fast = head.next

        while fast and fast.next: # find middle
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None
        prev = None

        while second: # reverse second half
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        
        # merge two halves
        first = head
        second = prev

        while second:
            temp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = temp1
            first = temp1
            second = temp2
            
        
        
    def printLinkedList(self, head: ListNode):
        curr = head
        while curr:
            print(curr.val)
            curr = curr.next
    
            
            
# node8 = ListNode(8)
# node7 = ListNode(7,node8)
# node6 = ListNode(6,node7)
# node5 = ListNode(5,node6)
# node4 = ListNode(4,node5)
# node3 = ListNode(3,node4)
# node2 = ListNode(2,node3)
# node1 = ListNode(1,node2)

node6 = ListNode(6,None)
node5 = ListNode(5,node6)
node4 = ListNode(4,node5)
node3 = ListNode(3,node4)
node2 = ListNode(2,node3)
node1 = ListNode(1,node2)
        
s = Solution()            
# print(s.printLinkedList(s.reorderList(node1)))
print(s.printLinkedList(s.reorderList(node1)))