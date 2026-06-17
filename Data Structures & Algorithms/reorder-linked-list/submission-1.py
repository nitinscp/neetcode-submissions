# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        

        # split the list into two halfs
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second_head = slow.next
        slow.next = None

        # reverse the second half
        prev = None
        current = second_head

        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        second_head = prev
        first_node = head
        second_node = second_head
        while second_node:
            first_next_node = first_node.next
            second_next_node = second_node.next
            first_node.next = second_node
            second_node.next = first_next_node
            first_node = first_next_node
            second_node = second_next_node
        
        

        
        