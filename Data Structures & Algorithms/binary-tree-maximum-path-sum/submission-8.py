# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.max_overall = -1001

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        max_with_root = self._maxPathSum(root)
        return self.max_overall
    
    def _maxPathSum(self, root: TreeNode) -> int:
        leftSum = 0
        rightSum = 0
        
        if root.left:
            leftSum = max(0, self._maxPathSum(root.left))
        if root.right:
            rightSum = max(0, self._maxPathSum(root.right))

        max_rooted_here = root.val + leftSum + rightSum
        self.max_overall = max(self.max_overall, max_rooted_here)

        max_extensible = root.val + max(leftSum, rightSum)
        
        return max_extensible