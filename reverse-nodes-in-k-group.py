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
        '''
        if head == None:
            return None


        #first loop done separately so we can define
        #our return only here

        p1 = p2 = head
        distance = 0

        while distance < k and p2.next:
            if not p2.next:
                return head
            p2 = p2.next
            distance += 1

        
        last_reversed = p2
        to_change = p1
        p1 = p1.next
        to_change.next = last_reversed
        last_reversed = to_change
        distance -= 1
        while distance > 0:
            to_change = p1
            p1 = p1.next
            to_change.next = last_reversed
            last_reversed = to_change
            distance -= 1

        return_head = last_reversed

        while p2:
            print(f"p2 is at {p2.val}")
            print(f"hello, distance is {distance}")

            if distance < k:
                p2 = p2.next
                distance += 1
            else:
                print(f"reverting inside loop at:\n"
                      f"p1= {p1}\n"
                      f"p2= {p2}")
                last_reversed = p2
                to_change = p1
                p1 = p1.next
                to_change.next = last_reversed
                last_reversed = to_change
                distance -= 1
                while distance > 0:
                    to_change = p1
                    p1 = p1.next
                    to_change.next = last_reversed
                    last_reversed = to_change
                    distance -= 1

        return return_head