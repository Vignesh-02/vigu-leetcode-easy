# Input: 1->2->2->1
# Output: True

# O(n) space
# O(n) time complexity


# class Solution:
#     def isPalindrome(self, head: ListNode) -> bool:
#         nums = []

#         while head:
#             nums.append(head.val)
#             head = head.next

#         l,r = 0, len(nums)-1
#         while l <= r:
#             if nums[l] != nums[r]:
#                 return False
#             l=l+1
#             r=r-1
#         return True

# O(1) memory
# o(n) time complexity

class Soltuion:
    def isPalindrome(self, head: ListNode) -> bool:
        fast = head
        slow = head

        # find middle(slow)
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # reversing second half
        prev = None
        while slow:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp
        
        # og linked list 1 2 3 4 3 2 1
        # Now the linked list looks like below
        # 1->2->3->4->None  None<-4<-3<-2<-1
        # head is on 1(top) and prev is on 1(bottom)
        left, right = head, prev
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next
        return True