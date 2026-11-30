# Definition for singly-linked list.
from utils import listToLinkedList, printLinkedList

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        counter = 0 
        dummy = ListNode(0,head)
        left = dummy
        right = head
        while counter < n:
            right = right.next
            counter += 1
        while right:
            left = left.next
            right = right.next
        left.next = left.next.next
        return dummy.next
    
s = Solution()    
nums = [1,2,3,4,5]
n = 2
head = listToLinkedList(nums)
printLinkedList(s.removeNthFromEnd(head,n))