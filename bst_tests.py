import sys
import unittest
from typing import *
from dataclasses import dataclass
sys.setrecursionlimit(10**6)

from bst import *

@dataclass(frozen=True)
class Point2:
    x: float
    y: float

class BSTTests(unittest.TestCase):
    def test_is_empty(self) -> None:
        # empty
        emptyTree = BinarySearchTree(
            lambda a, b: a < b,
            None
        )
        self.assertEqual(True, is_empty(emptyTree))

        # int
        intTree = BinarySearchTree(
            lambda a, b: a < b,
            Node(0, None, None)
        )
        self.assertEqual(False, is_empty(intTree))

        # string
        stringTree = BinarySearchTree(
            lambda a, b: a < b,
            Node("a word", None, None)
        )
        self.assertEqual(False, is_empty(stringTree))

        # point
        pointTree = BinarySearchTree(
            lambda a, b: a < b,
            Node(Point2(0, 0), None, None)
        )
        self.assertEqual(False, is_empty(pointTree))

    def test_insert(self) -> None:
        int_lt = lambda a, b: a < b
        emptyTree = BinarySearchTree(
            int_lt,
            None
        )
        self.assertEqual(
            BinarySearchTree(int_lt, Node(1, None, None)), 
            insert(emptyTree, 1))
        
        # todo: finish

    def test_lookup(self) -> None:
        pass

    def test_delete(self) -> None:
        pass

if (__name__ == '__main__'):
    unittest.main() 
