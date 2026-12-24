# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return 0
        node = []
        curr = head
        while curr:
            node.append(curr)
            curr = curr.next
        s = 0
        e = len(node)-1
        while s < e:
            node[s].next = node[e]
            s+=1
            if s == e:
                break
            node[e].next = node[s]
            e-=1
        node[s].next = None   
        