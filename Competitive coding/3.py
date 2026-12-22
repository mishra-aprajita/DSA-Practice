# Reverse a Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def reverse(head):
    prev = None
    curr = head

    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node

    return prev

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

head = reverse(head)

while head:
    print(head.data, end=" -> ")
    head = head.next