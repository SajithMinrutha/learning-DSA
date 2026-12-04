class Node:
    def __init__(self, data):
        self.data = data
        self.left: None | Node = None
        self.right: None | Node = None


def main():
    root = Node(10)
    root.left = Node(15)
    root.right = Node(12)
    root.left.left = Node(20)


if __name__ == "__main__":
    main()
