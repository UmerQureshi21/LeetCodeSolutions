# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        multiplier = 1
        num1 = None
        num2 = None
        curr1 = l1
        while curr1:
            num1 += (curr1.val * multiplier)
            multiplier *= 10
            curr1 = curr1.next
        multiplier = 1
        curr2 = l2
        while curr2:
            num2 += (curr2.val * multiplier)
            multiplier *= 10
            curr2 = curr2.next
        total = num1 + num2
        digits = []
        while total > 1:
            digit = total % 10
            total = (total - digit) / 10
            digits.append(digit)
        dummy = ListNode()
        curr = dummy
        for num in digits.reverse():
            curr.next = ListNode(num)
            curr = curr.next
        return dummy.next