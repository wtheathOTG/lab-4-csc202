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
        emptyTree = BinarySearchTree(lambda a, b: a < b, None)
        self.assertEqual(True, is_empty(emptyTree))

        # int
        intTree = BinarySearchTree(lambda a, b: a < b, Node(0, None, None))
        self.assertEqual(False, is_empty(intTree))

        # string
        stringTree = BinarySearchTree(lambda a, b: a < b, Node("a word", None, None))
        self.assertEqual(False, is_empty(stringTree))

        # point
        pointTree = BinarySearchTree(lambda a, b: a < b, Node(Point2(0, 0), None, None))
        self.assertEqual(False, is_empty(pointTree))

    def test_insert(self) -> None:
        intstr_lt = lambda a, b: a < b
        emptyTree = BinarySearchTree(intstr_lt, None)
        self.assertEqual(
            BinarySearchTree(intstr_lt, Node(1, None, None)), insert(emptyTree, 1)
        )
        self.assertEqual(
            BinarySearchTree(intstr_lt, Node("a", None, None)), insert(emptyTree, "a")
        )

        strTree = BinarySearchTree(
            intstr_lt,
            Node("l", Node("c", None, Node("g", None, None)), Node("w", None, None)),
        )
        self.assertEqual(
            BinarySearchTree(
                intstr_lt,
                Node(
                    "l",
                    Node("c", None, Node("g", Node("d", None, None), None)),
                    Node("w", None, None),
                ),
            ),
            insert(strTree, "d"),
        )

        euclidean_lt = lambda a, b: a.x * a.x + a.y * a.y < b.x * b.x + b.y * b.y
        p_tree = BinarySearchTree(euclidean_lt, Node(Point2(1, 1), None, None))
        self.assertEqual(
            BinarySearchTree(
                euclidean_lt, Node(Point2(1, 1), Node(Point2(0.5, 1), None, None), None)
            ),
            insert(p_tree, Point2(0.5, 1)),
        )

    def test_lookup(self) -> None:
        intstr_lt = lambda a, b: a < b
        euclidean_lt = lambda a, b: a.x * a.x + a.y * a.y < b.x * b.x + b.y * b.y
        self.assertEqual(False, lookup(BinarySearchTree(intstr_lt, None), 0))
        self.assertEqual(
            True, lookup(BinarySearchTree(intstr_lt, Node(2, None, None)), 2)
        )
        self.assertEqual(
            True,
            lookup(
                BinarySearchTree(
                    intstr_lt,
                    Node(0, Node(-1, None, None), Node(3, Node(2, None, None), None)),
                ),
                2,
            ),
        )
        self.assertEqual(
            True,
            lookup(
                BinarySearchTree(
                    intstr_lt,
                    Node(
                        "g",
                        Node("b", None, None),
                        Node("y", Node("t", None, None), None),
                    ),
                ),
                "t",
            ),
        )
        self.assertEqual(
            False,
            lookup(
                BinarySearchTree(
                    intstr_lt,
                    Node(
                        "g",
                        Node("b", None, None),
                        Node("y", Node("u", None, None), None),
                    ),
                ),
                "t",
            ),
        )
        self.assertEqual(  # This will not work if 1,2 and 2,1 because of specifications
            True,
            lookup(
                BinarySearchTree(
                    euclidean_lt,
                    Node(
                        Point2(1, 1),
                        Node(Point2(0.2, 1), None, None),
                        Node(Point2(3, 2), Node(Point2(2, 1), None, None), None),
                    ),
                ),
                Point2(2, 1),
            ),
        )
        self.assertEqual(
            False,
            lookup(
                BinarySearchTree(
                    euclidean_lt,
                    Node(
                        Point2(1, 1),
                        Node(Point2(0.2, 1), None, None),
                        Node(Point2(3, 2), Node(Point2(2, 1.1), None, None), None),
                    ),
                ),
                Point2(2, 1),
            ),
        )

    def test_delete(self) -> None:
        intstr_lt = lambda a, b: a < b
        euclidean_lt = lambda a, b: a.x * a.x + a.y * a.y < b.x * b.x + b.y * b.y
        self.assertEqual(
            BinarySearchTree(intstr_lt, None),
            delete(BinarySearchTree(intstr_lt, None), 0),
        )
        self.assertEqual(
            BinarySearchTree(intstr_lt, None),
            delete(BinarySearchTree(intstr_lt, Node(2, None, None)), 2),
        )
        self.assertEqual(
            BinarySearchTree(intstr_lt, Node(-1, None, Node(3, None, None))),
            delete(
                BinarySearchTree(
                    intstr_lt, Node(0, Node(-1, None, None), Node(3, None, None))
                ),
                0,
            ),
        )
        self.assertEqual(
            BinarySearchTree(intstr_lt, Node(0, None, Node(3, None, None))),
            delete(
                BinarySearchTree(
                    intstr_lt, Node(0, Node(-1, None, None), Node(3, None, None))
                ),
                -1,
            ),
        )

        self.assertEqual(
            BinarySearchTree(
                intstr_lt,
                Node(
                    "u", Node("c", None, None), Node("y", Node("w", None, None), None)
                ),
            ),
            delete(
                BinarySearchTree(
                    intstr_lt,
                    Node(
                        "u",
                        Node("c", None, None),
                        Node("y", Node("v", None, Node("w", None, None)), None),
                    ),
                ),
                "v",
            ),
        )
        self.assertEqual(
            BinarySearchTree(
                euclidean_lt, Node(Point2(1, 1), Node(Point2(1, 0), None, None), None)
            ),
            delete(
                BinarySearchTree(
                    euclidean_lt,
                    Node(
                        Point2(1, 1),
                        Node(Point2(1, 0), None, None),
                        Node(Point2(1, 2), None, None),
                    ),
                ),
                Point2(1, 2),
            ),
        )


if __name__ == "__main__":
    unittest.main()
