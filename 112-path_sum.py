# given root and an integer targetSum,
# return true if the tree has a root-to-leaf path

# time - O(n)
# space - O(n) worst

class Solution:
    def path_sum(self,root,targetSum):

        def dfs(node, currSum):
            # if the provided root node is None
            if not node: 
                return False

            currSum += node.val
            
            # if it is a leaf node 
            if not node.left and not node.right:
                return currSum == targetSum
            
            return (dfs(node.left, currSum) or 
                    dfs(node.right, currSum))
        
        return dfs(root, 0)
    
    

s = Solution()


# time - O(n)
# space - O(n) worst case otherwise O(log n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# class Solution:
#     def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
#         if root is None:
#             return False
#         if (root.left == None and root.right == None):
#             return targetSum - root.val == 0
#         return self.hasPathSum(root.left, targetSum - root.val) or self.hasPathSum(root.right, targetSum - root.val) 
        
