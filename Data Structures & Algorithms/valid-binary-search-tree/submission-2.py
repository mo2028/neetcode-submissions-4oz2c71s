# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.helper(float("-inf"), float("inf"), root)

    #               8
    #         5            10
    #     3       6      9      11      
    # 2      4               

# [at least , at most]
# go left [at most (upper bound)]
# got right[at least (lower bound)]

    def helper(self, lower, upper, node):
        if not node:
            return True
        if node.val >= upper or node.val <= lower:
            return False

        left = self.helper(lower, node.val, node.left)
        right = self.helper(node.val, upper, node.right)

        return left and right

















        