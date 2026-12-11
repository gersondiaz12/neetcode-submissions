# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # recursive dfs post-order
        self.diameter = 0 # res variable

        def dfs(root):
            height = 0 
            if not root:
                return 0
            
            left = dfs(root.left)
            right = dfs(root.right)

            height = 1 + max(left, right)
            self.diameter = max(self.diameter, left + right)
            return height
        
        dfs(root)
        return self.diameter
