"""
Name: Bramesh Patel
Date: 03/24/2026
File: singly_linked_list.py
Description:
Singly linked list implementation with all required operations.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:

    def __init__(self):
        self.head = None

    # ================= BUILD FORWARD =================
    def build_forward(self, values):

        for val in values:

            new_node = Node(val)

            if self.head is None:
                self.head = new_node

            else:
                current = self.head

                while current.next is not None:
                    current = current.next

                current.next = new_node

    # ================= BUILD BACKWARD =================
    def build_backward(self, values):

        for val in values:

            new_node = Node(val)
            new_node.next = self.head
            self.head = new_node

    # ================= DISPLAY =================
    def display(self):

        current = self.head

        print("Head -> ", end="")

        while current is not None:

            print(current.data, end=" -> ")
            current = current.next

        print("None")

    # ================= DELETE FIRST =================
    def delete_first(self):

        if self.head is not None:
            self.head = self.head.next

    # ================= DELETE LAST =================
    def delete_last(self):

        if self.head is None:
            return

        if self.head.next is None:
            self.head = None
            return

        current = self.head

        while current.next.next is not None:
            current = current.next

        current.next = None

    # ================= DELETE INTERIOR =================
    def delete_value(self, value):

        if self.head is None:
            return

        if self.head.data == value:
            self.head = self.head.next
            return

        current = self.head

        while current.next is not None:

            if current.next.data == value:
                current.next = current.next.next
                return

            current = current.next

    # ================= REMOVE ALL =================
    def remove_all(self, value):

        # Remove from beginning
        while self.head is not None and self.head.data == value:
            self.head = self.head.next

        current = self.head

        # Remove from rest
        while current is not None and current.next is not None:

            if current.next.data == value:
                current.next = current.next.next

            else:
                current = current.next

    # ================= REVERSE DISPLAY =================
    def display_reverse_nr(self):

        stack = []
        current = self.head

        # Push all values into stack
        while current is not None:
            stack.append(current.data)
            current = current.next

        print("None <- ", end="")

        # Pop values (reverse order)
        while len(stack) > 0:
            print(stack.pop(), end=" <- ")

        print("Head")