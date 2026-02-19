# return the node at which the two lists intersect
# we cannot modify the original two linked lists


# if we are using extra memory, we can store the first linked list's values in a hashmap





# follow up - runs in O(m+n) time and uses only O(1) mmemory




# time - O(n+m)
# space - O(1)


# By switching the pointers between the two lists, the algorithm ensures that both pointers traverse the same number of nodes. If an intersection exists, both pointers will eventually meet at that node; otherwise, they will both reach the end of the lists (None) at the same time.





class Solution:
    def getIntersectionNode(self, headA, headB):
        l1, l2 = headA, headB
        while l1 != l2:
            l1 = l1.next if l1 else headB
            l2 = l2.next if l2 else headA
        return l1

