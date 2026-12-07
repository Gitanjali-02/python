
# Program: Remove Duplicates from Singly Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    # Insert node at the end
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node

    # Display linked list
    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # Remove duplicate elements
    def remove_duplicates(self):
        current = self.head
        seen = set()
        previous = None

        while current:

            if current.data in seen:
                # Remove duplicate node
                previous.next = current.next
            else:
                seen.add(current.data)
                previous = current

            current = current.next

# Main program
ll = LinkedList()

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i + 1}: "))
    ll.insert(value)

print("\nOriginal Linked List:")
ll.display()

ll.remove_duplicates()

print("\nLinked List after removing duplicates:")
ll.display()