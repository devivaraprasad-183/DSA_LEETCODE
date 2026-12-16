# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        temp = head
        st1 = []
        st2 = []

        while temp:
            st1.append(temp.val)
            temp = temp.next

        temp = head

        for i in range(len(st1)):
            if i%2==0:
                st2.append(st1[i])

        for i in range(len(st1)):
            if i%2==1:
                st2.append(st1[i])


        while temp:
            temp.val = st2[0]
            st2.pop(0)
            temp = temp.next

        return head