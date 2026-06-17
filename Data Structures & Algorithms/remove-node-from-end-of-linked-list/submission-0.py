# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        node_count = 0

        node = head

        while node :
            node = node.next
            node_count += 1

        remove_node_position = node_count - n 

        if remove_node_position == 0:
            head = head.next
            return head
        
        position = 0
        dummy_node = ListNode()
        dummy_node.next = head
        while position < remove_node_position:
            position += 1
            dummy_node = dummy_node.next
        
        next_node = dummy_node.next
        dummy_node.next = dummy_node.next.next
        next_node.next = None
        return head
        