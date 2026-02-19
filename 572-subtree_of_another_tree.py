# we need to find whether subRoot is a subtree of the tree root.


# s is root and t is subtree


# Time Complexity: O(n * m), where n is the number of nodes in the root tree and m is the number of nodes in the subRoot tree.
# Space Complexity: O(h), where h is the height of the root tree (in the worst case, O(n)).

class Solution:
    def isSubTree(self, s, t):
        if not t: return True
        if not s: return False

        if self.sameTree(s, t):
            return True
        
        return (self.isSubTree(s.left, t) or 
        self.isSubTree(s.right, t))

    def sameTree(self, s, t):

        # an empty tree is a sub tree
        if not s and not t:
            return True
        
        # if the roots are same
        if s and t and s.val == t.val:
            return (self.sameTree(s.left, t.left) and 
                    self.sameTree(s.right, t.right))

        return False


#         Step-by-Step Execution:
# First Call: isSubTree(s=3, t=4)

# t is not None and s is not None, so we move forward.
# Call sameTree(s=3, t=4) to check if the trees rooted at nodes 3 and 4 are the same.
# First Call: sameTree(s=3, t=4)

# The root values of s and t don't match (3 != 4), so return False.
# Continue with isSubTree(s=3, t=4)

# Since the trees rooted at 3 and 4 are not the same, we now check the left and right subtrees of s.
# Call isSubTree(s=4, t=4) to check the left subtree of s.
# Second Call: isSubTree(s=4, t=4)

# t is not None and s is not None, so we move forward.
# Call sameTree(s=4, t=4) to check if the trees rooted at nodes 4 and 4 are the same.
# Second Call: sameTree(s=4, t=4)

# The root values match (4 == 4), so we now recursively check the left and right subtrees.
# Call sameTree(s=1, t=1) to check the left subtrees.
# Third Call: sameTree(s=1, t=1)

# The root values match (1 == 1), and both left and right children are None for both s and t.
# Return True for both the left and right subtree checks.
# Back to sameTree(s=4, t=4)

# The left subtree check returned True. Now, call sameTree(s=2, t=2) to check the right subtrees.
# Fourth Call: sameTree(s=2, t=2)

# The root values match (2 == 2), and both left and right children are None for both s and t.
# Return True for both the left and right subtree checks.
# Back to sameTree(s=4, t=4)

# Both the left and right subtree checks returned True, so return True.
# Back to isSubTree(s=4, t=4)

# Since sameTree(s=4, t=4) returned True, isSubTree(s=4, t=4) also returns True.
# Final Result:

# Since t is found to be a subtree of s, the final result is True.

