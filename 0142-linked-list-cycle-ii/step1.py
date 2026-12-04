# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None
        curr = head
        visited = set()
        visited.add(curr)
        while curr.next is not None:
            for node in visited:
                if curr.next == node:
                    return node
            visited.add(curr.next)
            curr = curr.next
        return None


        