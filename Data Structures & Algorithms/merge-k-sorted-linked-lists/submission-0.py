# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        min_heap = []
        unique_id = 0
        for head_node in lists:
            heapq.heappush(min_heap,(head_node.val,unique_id, head_node))
            unique_id += 1
        dummy_node = ListNode(0)
        current_node = dummy_node
        
        while min_heap :
            val, _, node = heapq.heappop(min_heap)
            current_node.next = node
            current_node = current_node.next
            
            if node.next:
                heapq.heappush(min_heap, (node.next.val, unique_id, node.next))
                unique_id += 1
        return dummy_node.next

        