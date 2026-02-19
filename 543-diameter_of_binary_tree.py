# Given a binary tree, you need to compute the length of the diameter of the binary tree
# The diameter of a binary tree is the length of the longest path between any two nodes in a tree.
# This path may or may not pass through the root

# Brute force solution will take O(n2)
# Our solution should take at most O(n) time

# We are following a bottom-up approach

class Solution:
    # def diameterOfBinaryTree(self, root: TreeNode) -> int:
    #     res = [0]

    #     def dfs(root):
    #         if not root:
    #             return -1
    #         left = dfs(root.left)
    #         right = dfs(root.right)
    #         # 2 + left + right gives the diameter
    #         res[0] = max(res[0],2 + left + right)
            
    #         # Here, we return the height of each node
    #         return 1 + max(left,right)

    #     dfs(root)
    #     return res[0]
    




# class Solution:
#     def diameterOfBinaryTree(self, root: TreeNode) -> int:
#         # Initialize the diameter to be zero
#         self.diameter = 0
        
#         def dfs(node):
#             if not node:
#                 return 0  # The height of an empty node is 0
            
#             # Recursively find the height of left and right subtrees
#             left_height = dfs(node.left)
#             right_height = dfs(node.right)
            
#             # Update the diameter. The current node's diameter is left + right height
#             self.diameter = max(self.diameter, left_height + right_height)
            
#             # Return the height of the current node: 1 + max(left_height, right_height)
#             return 1 + max(left_height, right_height)
        
#         # Start DFS from the root
#         dfs(root)
        
#         # The diameter is stored in self.diameter
#         return self.diameter
