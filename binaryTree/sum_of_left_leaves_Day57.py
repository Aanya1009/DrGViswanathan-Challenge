def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        total=0
        if root.left and not root.left.left and not root.left.right:
            total+=root.left.val
        total+=self.sumOfLeftLeaves(root.left)
        total+=self.sumOfLeftLeaves(root.right)
        return total


        