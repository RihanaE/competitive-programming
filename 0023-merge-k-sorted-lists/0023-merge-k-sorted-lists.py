# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        
        heap = []

        for i, node in enumerate(lists):
            if node:
                heap.append((node.val, i, node))

        heapify(heap)

        dummy = ListNode()
        tail = dummy

        while heap:
            _, i, node = heappop(heap)

            tail.next = node
            tail = node

            if node.next:
                heappush(heap, (node.next.val, i, node.next))

        return dummy.next