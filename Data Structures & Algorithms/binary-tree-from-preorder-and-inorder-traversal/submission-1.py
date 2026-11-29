# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        # Store the index of each value in inorder
        positions = {val: i for i, val in enumerate(inorder)}

        self.pre_idx = 0

        def helper(left, right):

            # No nodes in this subtree
            if left > right:
                return None

            # Get root from preorder
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1

            root = TreeNode(root_val)

            # Find root position in inorder
            mid = positions[root_val]

            # Construct left and right subtrees
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)

            return root

        return helper(0, len(inorder) - 1)