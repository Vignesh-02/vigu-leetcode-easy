# Given the head of a sorted linked list, delete all duplicates
# such that each element appears only once. Return the list sorted as well

# hashmap?

# a dummy node is not required as the head node does not change


# we can use 2 loops

# Time Complexity - O(n)
# Space Complexity - O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def remove_duplicates_in_sorted_array(self, head):
        curr = head

        # inner loop - duplicates
        # outer loop - unique values
        while curr:
            while curr.next and curr.next.val == curr.val:
                curr.next = curr.next.next
            curr = curr.next
        return head




head = ListNode(1)
node2 = ListNode(1)
node3 = ListNode(2)
node4 = ListNode(3)
node5 = ListNode(3)

head.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

# Create an instance of the Solution class
solution = Solution()

# Call the remove_duplicates_in_sorted_array function
result = solution.remove_duplicates_in_sorted_array(head)

# Print the sorted linked list after removing duplicates
while result:
    print(result.val)
    result = result.next