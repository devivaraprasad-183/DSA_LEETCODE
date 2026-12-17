# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        temp = head
        prev = None
        prev1 = head
        count = 0
        if not head or not temp.next or left ==right:
            return  head
        t = left
        while left>1:
            prev = temp
            temp = temp.next
            left-=1
        prev1 = prev
        start = temp
        k = right - t+1
        while k!=0:
            next = temp.next
            temp.next = prev
            prev = temp
            temp = next
            k-=1
        start.next = temp
        if prev1:
            prev1.next = prev
        else:
            head = prev
        return head