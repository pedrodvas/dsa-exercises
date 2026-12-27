# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        '''solution: I will use a two pointer approach
        everytime p1 and p2 are k nodes apart, I will 
        set p1->p2, and then go walking through the list
        setting the pointer of p1 to the previous node p1
        was at.

        problems: I need to make sure that the last pointer
        of the previous window will point to the first of
        the next one.
        another one: for the first reversion, I need to keep
        track of what I should return

        because of this, I can create a function that reverses
        a window, with limits
        [A,B]
        this functions will: 
        - store what B points to inside a variable
        - revert() everything inside our limits
        - in the end, it will make A point to the correct node
        - return the first pointer of this reverted part
            -this will be used to merge with the list before

        now, in the revert() part:
        we will have:
        - last correct = part that is already ok
        - curr = node that we will change who they point to
        - next = curr.next, which will be the next one we iterate

        but couldn't we only use the revert function?
        '''
        if head == None:
            return None
        if k == 0:
            return head

        ret_node = ListNode(val=0, next = head)

        distance = 0
        p_before = ret_node
        p2 = ret_node.next

        while p2 != None:
            if distance < k - 1:
                p2 = p2.next
                distance += 1
            else:
                window_first = reverse(p_before.next, p2)
                next_before = p_before.next
                p_before.next = window_first
                p_before = next_before
                p2 = p_before.next
                distance = 0

        return ret_node.next

def reverse(first, last):
    last_ok = last.next
    outer_node = last.next

    curr = first
    while curr != outer_node:
        next = curr.next
        curr.next = last_ok
        last_ok = curr
        curr = next

    return last_ok