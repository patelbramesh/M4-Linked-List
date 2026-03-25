"""
Name: Bramesh Patel
Date: 03/24/2026
File: main.py
Description:
Runs all tests for linked list project.
"""

from singly_linked_list import SinglyLinkedList
from split_evens_odds import SplitEvensOdds


# ================= FORWARD TEST =================
def test_forward():

    print("---- Build a forward list ----")

    lst = SinglyLinkedList()
    lst.build_forward([10, 20, 30, 40, 50])
    lst.display()

    print("Delete the first node:")
    lst.delete_first()
    lst.display()

    print("Delete the last node:")
    lst.delete_last()
    lst.display()

    print("Delete the interior node:")
    lst.delete_value(30)
    lst.display()


# ================= BACKWARD TEST =================
def test_backward():

    print("\n---- Build a backward list ----")

    lst = SinglyLinkedList()
    lst.build_backward([10, 20, 30, 40, 50])
    lst.display()


# ================= REVERSE TEST =================
def test_reverse():

    print("\n---- Non-recursive reverse print test ----")

    lst = SinglyLinkedList()
    lst.build_forward([10, 20, 30, 40, 50])

    print("Original:")
    lst.display()

    print("Reverse order:")
    lst.display_reverse_nr()


# ================= REMOVE ALL TEST =================
def test_remove_all():

    print("\n---- Remove all test ----")

    lst = SinglyLinkedList()
    lst.build_forward([1, 2, 4, 6, 1, 3, 6])
    lst.display()

    print("Removing 1:")
    lst.remove_all(1)
    lst.display()

    print("Removing 6:")
    lst.remove_all(6)
    lst.display()


# ================= SPLIT TEST =================
def test_split():

    print("\n---- Split Even/Odd ----")

    lst = SplitEvensOdds()
    lst.build_forward([1,2,3,4,5,6,7,8,15,14,13,12,11,10,9])

    print("Original List:")
    lst.display()

    evens, odds = lst.split()

    print("\nEven List:")
    evens.display()

    print("Odd List:")
    odds.display()

    print("Original List after split:")
    lst.display()


# ================= MAIN =================
if __name__ == "__main__":

    test_forward()
    test_backward()
    test_reverse()
    test_remove_all()
    test_split()