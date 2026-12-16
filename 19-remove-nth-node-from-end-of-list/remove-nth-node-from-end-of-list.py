# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp  = head
        count = 0
        while temp:
            count+=1
            temp  = temp.next
        temp = head
        v = count - n
        if v==0:
            return head.next
        while v >1 :
            temp = temp.next
            v-= 1
        if temp.next != None:
            # temp.val = temp.next.val
            temp.next = temp.next.next
        # if temp.next and temp.next.next == None:
        #     temp.next = None
  
        return head