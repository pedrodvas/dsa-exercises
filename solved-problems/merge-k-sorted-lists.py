# Definition for singly-linked list.
import heapq
'''
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next'''
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if lists == None:
            return None
        curr_elem_heap = []
        for i in range(len(lists)):
            if lists[i] != None:
                curr_elem_heap.append([lists[i].val, i, lists[i]])
        if not curr_elem_heap:
            return None
        curr_elem_heap.sort()

        print(f"current heap is:\n {curr_elem_heap}")
        head = curr = ListNode(0)
        while curr_elem_heap:
            #remove one element and check
            #if element's list empty, remove it
            #if element's list not empty, add the
            #next one
            [val, list, node] = heapq.heappop(curr_elem_heap)
            curr.next = node
            curr = node
            if node.next:
                new_node = node.next
                new_val = new_node.val
                new_list = list
                heapq.heappush(curr_elem_heap, [new_val, new_list, new_node])

        return head.next