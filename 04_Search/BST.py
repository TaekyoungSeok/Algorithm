class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def search(self, key):
        current = self.root

        while current is not None:
            if key == current.key:
                return current

            elif key < current.key:
                current = current.left

            else:
                current = current.right

        return None

    def insert_recursive(self, key):
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return TreeNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)

        else:
            node.right = self._insert_recursive(node.right, key)

        return node

    def insert_while(self, key):
        newnode = TreeNode(key)

        if self.root is None:
            self.root = newnode
            return

        parent = None
        current = self.root

        while current is not None:
            parent = current

            if key < current.key:
                current = current.left

            else:
                current = current.right

        if key < parent.key:
            parent.left = newnode

        else:
            parent.right = newnode

    def delete(self, key):
        parent = None
        current = self.root

        while current is not None:
            if key == current.key:
                break

            parent = current

            if key < current.key:
                current = current.left

            else:
                current = current.right

        if current is None:
            return

        if current is self.root:
            self.root = self._delete_node(current)

        elif current is parent.left:
            parent.left = self._delete_node(current)

        else:
            parent.right = self._delete_node(current)

    def _delete_node(self, node):
        if node.left is None and node.right is None:
            return None

        elif node.left is None:
            return node.right

        elif node.right is None:
            return node.left

        else:
            parent = node
            successor = node.right

            while successor.left is not None:
                parent = successor
                successor = successor.left

            node.key = successor.key

            if successor is node.right:
                node.right = successor.right
                
            else:
                parent.left = successor.right

            return node