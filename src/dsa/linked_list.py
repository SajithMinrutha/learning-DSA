class Node:
    def __init__(self, data):
        self.data = data
        self.next: Node | None = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    def search(self, target):
        current = self.head

        while current is not None:
            if current.data == target:
                return True

            current = current.next

        return False

    def delete(self, target):
        if self.head is None:
            return

        if self.head.data == target:
            self.head = self.head.next
            return

        current = self.head

        while current.next is not None:
            if current.next.data == target:
                current.next = current.next.next
                return

            current = current.next


def main():
    my_list = LinkedList()
    my_list.insert_at_end(10)
    my_list.insert_at_end(20)
    my_list.insert_at_end(30)
    my_list.insert_at_beginning(5)
    my_list.display()
    print(my_list.search(20))
    my_list.delete(20)
    my_list.display()


if __name__ == "__main__":
    main()
