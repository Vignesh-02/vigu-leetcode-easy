        
# Time Complexity: O(n)
# Space Complexity: O(1)

# Iterative solution
# class Solution:
#     def reverseList(self,head: ListNode) -> ListNode:
#         prev, curr = None, head

#         while curr:
#             nextVal = curr.next
#             curr.next = prev
#             prev = curr
#             curr = nextVal
#         return prev





# T O(n), M O(n)

# recursive solution
class Solution:
    def reverseList(self,head: ListNode) -> ListNode:
        
        if not head:
            return None
        
        newHead = head
        if head.next:
            newHead = self.reverseList(head.Next)
            # reversing the link

            # Here we are setting the next of 5 to he 4
            head.next.next = head
        head.next = None
        
        return newHead



# Each recursive call works on its own copy of head.next, and by the 
# time head.next = None is executed in backtracking, the next recursive call has already done its work. 
# The link that gets reversed does not need the previous head.next, so setting it to None doesn't
# interfere with subsequent recursive steps.

# The recursion unwinds in such a way that the reversal happens first, and head.next is 
# only nulled after its job in the recursion is done.








# The explanation of the recursive solution
# Initially, the head is pointing to the first node (1).

# The reverseList function is called with head as the argument:

# head = 1
# Since head is not None, the code proceeds.

# newHead is initialized as head (1).
# The code checks if there is a next node (head.next):

# Since head has a next node (2), the reverseList function is recursively called on the next node (2).
# The recursive call to reverseList:

# head = 2
# Steps 2-4 are repeated for the new call with head as 2:

# newHead is initialized as head (2).
# The code checks if there is a next node (head.next):
# Since head has a next node (3), the reverseList function is recursively called on the next node (3).
# The recursive call to reverseList:

# head = 3
# Steps 2-4 are repeated for the new call with head as 3:

# newHead is initialized as head (3).
# The code checks if there is a next node (head.next):
# Since head has a next node (4), the reverseList function is recursively called on the next node (4).
# The recursive call to reverseList:

# head = 4
# Steps 2-4 are repeated for the new call with head as 4:

# newHead is initialized as head (4).
# The code checks if there is a next node (head.next):
# Since head has a next node (5), the reverseList function is recursively called on the next node (5).
# The recursive call to reverseList:

# head = 5
# Steps 2-4 are repeated for the new call with head as 5:

# newHead is initialized as head (5).
# The code checks if there is a next node (head.next):
# Since head does not have a next node, the recursive calls stop, and the function starts backtracking.
# During the backtracking process:

# At the recursive call with head as 5:
# head.next is set to None.
# newHead (5) is returned to the previous recursive call (4).
# At the recursive call with head as 4:

# head.next is set to None.
# newHead (5) is returned to the previous recursive call (3).
# At the recursive call with head as 3:

# head.next is set to None.
# newHead (5) is returned to the previous recursive call (2).
# At the recursive call with head as 2:

# head.next is set to None.
# newHead (5) is returned to the initial call of reverseList (1).
# At the initial call of reverseList with head as 1:

# head.next is set to None.
# newHead (5) is returned as the final result.
# The resulting reversed linked list: 5 -> 4 -> 3 -> 2 -> 1

