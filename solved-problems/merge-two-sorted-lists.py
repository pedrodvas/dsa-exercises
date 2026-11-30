# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if list1 is None and list2 is None:
            return None
        elif list2 is None:
            true_head = list1
            p1 = true_head.next
            p2 = list2
        elif list1 is None:
            true_head = list2
            p1 = list1
            p2 = true_head.next
        else:
            if list1.val < list2.val:
                true_head = list1
                p1 = true_head.next
                p2 = list2
            else:
                true_head = list2
                p1 = list1
                p2 = true_head.next

        curr_node = true_head

        while p1 != None or p2 != None:
            if p1 == None:
                #walk with p2
                curr_node.next = p2
                curr_node = curr_node.next
                p2 = p2.next
            elif p2 == None:
                #walk with p1
                curr_node.next = p1
                curr_node = curr_node.next
                p1 = p1.next
            else:
                #compare and walk
                if p1.val < p2.val:
                    curr_node.next = p1
                    curr_node = curr_node.next
                    p1 = p1.next
                else:
                    curr_node.next = p2
                    curr_node = curr_node.next
                    p2 = p2.next

        return true_head