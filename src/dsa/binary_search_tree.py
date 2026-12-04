class Node:
    def __init__(self, data):
        self.data = data
        self.left: None | Node = None
        self.right: None | Node = None


class BinarySearchTree:
    """Time complexity:
    Average: O(log n)
    Best: O(log n)
    Worst: O(n)
    """

    def __init__(self):
        self.root: None | Node = None

    def insert(self, data):
        if self.root is None:
            self.root = data
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, current, data):
        if data < current.data:
            if current.left is None:
                current.left = Node(data)
            else:
                self._insert_recursive(current.left, data)
        elif data > current.data:
            if current.right is None:
                current.right = Node(data)
            else:
                self._insert_recursive(current.right, data)

    def search(self, data):
        current = self.root

        while current is not None:
            if data == current.data:
                return True

            elif data < current.data:
                current = current.left

            else:
                current = current.right

        return False


def main():
    bst = BinarySearchTree()

    for number in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(number)

    print(bst.search(40))
    print(bst.search(90))


if __name__ == "__main__":
    main()
