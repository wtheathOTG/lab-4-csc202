import sys
import unittest
from typing import *
from dataclasses import dataclass
import math
import matplotlib.pyplot as plt
import numpy as np
import random

sys.setrecursionlimit(10**6)
import time

from bst import *

TREES_PER_RUN: int = 10_000
N_MAX: int = 300


def example_graph_creation() -> None:
    # Return log-base-2 of 'x' + 5.
    def f_to_graph(x: int) -> float:
        # total = 0
        # for _ in range(TREES_PER_RUN):
        #     total += height(random_tree(x).tree)

        # return total / TREES_PER_RUN
        total = 0
        tree = random_tree(x)
        for _ in range(TREES_PER_RUN):
            start = time.time()
            insert(tree, random.random())
            total += time.time() - start

        return total / TREES_PER_RUN

    # here we're using "list comprehensions": more of Python's
    # syntax sugar.
    x_coords: List[int] = [i for i in range(1, N_MAX + 1, 2)]
    y_coords: List[float] = [f_to_graph(x) for x in x_coords]

    # Could have just used this type from the start, but I want
    # to emphasize that 'matplotlib' uses 'numpy''s specific array
    # type, which is different from the built-in Python array
    # type.
    x_numpy: np.ndarray = np.array(x_coords)
    y_numpy: np.ndarray = np.array(y_coords)

    plt.plot(x_numpy, y_numpy, label="log_2(x)")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("Example Graph")
    plt.grid(True)
    plt.legend()
    plt.show()


# Returns a random tree with n nodes
def random_tree(n: int) -> BinarySearchTree:
    res = BinarySearchTree(lambda a, b: a < b, None)
    for _ in range(n):
        res = insert(res, random.random())
    return res


# returns the height of a binary tree
def height(root: BinTree) -> int:
    if not root:
        return 0
    return 1 + max(height(root.left), height(root.right))


if __name__ == "__main__":
    example_graph_creation()
