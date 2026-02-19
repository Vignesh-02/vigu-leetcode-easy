
# class TreeNode:
#     def __init__(self, x) -> None:
#         self.val = x
#         self.left = None
#         self.right = None

# Time complexity => O(logn) as we check one node at each level which is equal to the height 
# of the binary search tree

# Space complexity => O(1) as we do not use any extra memory 

class Solution:
    def lowestCommonAncestor(self, root, p, q):
        cur = root

        while cur:
            if p.val > cur.val and q.val > cur.val:
                cur = cur.right
            elif p.val < cur.val and q.val < cur.val:
                cur = cur.right
            else:
                # if a split occurs or one of the elements is the root,then
                # the root is the lowest common ancestor
                return cur