"""
Name: Bramesh Patel
Date: 03/24/2026
File: split_evens_odds.py
Description:
Splits linked list into even and odd lists.
"""

from singly_linked_list import SinglyLinkedList


class SplitEvensOdds(SinglyLinkedList):

    def split(self):

        even_list = SinglyLinkedList()
        odd_list = SinglyLinkedList()

        current = self.head

        # Clear original list
        self.head = None

        while current is not None:

            next_node = current.next
            current.next = None

            # EVEN NODE
            if current.data % 2 == 0:

                if even_list.head is None:
                    even_list.head = current

                else:
                    temp = even_list.head

                    while temp.next is not None:
                        temp = temp.next

                    temp.next = current

            # ODD NODE
            else:

                if odd_list.head is None:
                    odd_list.head = current

                else:
                    temp = odd_list.head

                    while temp.next is not None:
                        temp = temp.next

                    temp.next = current

            current = next_node

        return even_list, odd_list