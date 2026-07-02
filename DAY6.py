from collections import deque

# Define TreeNode only once
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:

    # 104. Maximum Depth of Binary Tree
    def maxDepth(self, root):
        if root is None:
            return 0

        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        return 1 + max(left_depth, right_depth)

    # 226. Invert Binary Tree
    def invertTree(self, root):
        if root is None:
            return None

        # Swap left and right child
        root.left, root.right = root.right, root.left

        # Recursively invert subtrees
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root

    # 102. Binary Tree Level Order Traversal
    def levelOrder(self, root):
        if root is None:
            return []

        result = []
        queue = deque([root])

        while queue:
            level = []

            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(level)

        return result


# Preorder Traversal (used for invertTree)
def preorder(root):
    if root:
        print(root.val, end=" ")
        preorder(root.left)
        preorder(root.right)


obj = Solution()
root1 = TreeNode(3)
root1.left = TreeNode(9)
root1.right = TreeNode(20)
root1.right.left = TreeNode(15)
root1.right.right = TreeNode(7)
print("Maximum Depth:", obj.maxDepth(root1))


root2 = TreeNode(4)
root2.left = TreeNode(2)
root2.right = TreeNode(7)
root2.left.left = TreeNode(1)
root2.left.right = TreeNode(3)
root2.right.left = TreeNode(6)
root2.right.right = TreeNode(9)
print("\nBefore Invert:")
preorder(root2)
obj.invertTree(root2)
print("\nAfter Invert:")
preorder(root2)
print()



root3 = TreeNode(3)
root3.left = TreeNode(9)
root3.right = TreeNode(20)
root3.right.left = TreeNode(15)
root3.right.right = TreeNode(7)

print("\nLevel Order Traversal:")
print(obj.levelOrder(root3))