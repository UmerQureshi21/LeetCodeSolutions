from typing import List

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def listToLinkedList(nums: List[int]) -> ListNode:
    dummy = ListNode()
    curr = dummy
    for num in nums:
        curr.next = ListNode(num)
        curr = curr.next
    return dummy.next

def printLinkedList(head: ListNode):
    curr = head
    while curr:
        print(curr.val)
        curr = curr.next



