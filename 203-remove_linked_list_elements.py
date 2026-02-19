# removing elements from linked list
# class ListNode:
    # def __init__(self, val=0, next=None):
        # self.val = val
        # self.next = next
    

# Time Complexity - O(n)
# Space Complexity - O(1)

class Solution: 
    def removeElements(self, head: ListNode, val: int) -> ListNode:
        # Inserting the dummy node right before the head
        dummy = ListNode(next=head)
        prev, curr = dummy, head

        while curr:
            next = curr.next

            if curr.val == val:
                prev.next = next
            else:
                prev = curr
            
            curr = next

        return dummy.next