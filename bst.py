import sys
import unittest
from typing import *
from dataclasses import dataclass

sys.setrecursionlimit(10**6)

BinTree: TypeAlias = Optional["Node"]


@dataclass(frozen=True)
class Node:
    value: Any
    left: BinTree
    right: BinTree


@dataclass(frozen=True)
class BinarySearchTree:
    comes_before: Callable[[Any, Any], bool]
    tree: BinTree


# Returns if the root node is absent in a BST
def is_empty(tree: BinarySearchTree) -> bool:
    return tree.tree == None


# Returns a new BST with the value inserted into the original BST
def insert(tree: BinarySearchTree, value: Any) -> BinarySearchTree:
    def _insert(root: BinTree, is_lt: Callable[[Any, Any], bool]) -> BinTree:
        nonlocal value
        match root:
            case None:
                return Node(value, None, None)
            case Node(root_v, l, r):
                if not is_lt(value, root_v):
                    if not is_lt(root_v, value):
                        return root

                    return Node(root_v, l, _insert(r, is_lt))

                return Node(root_v, _insert(l, is_lt), r)

    return BinarySearchTree(tree.comes_before, _insert(tree.tree, tree.comes_before))


# Returns whether a value exists in a BST
def lookup(tree: BinarySearchTree, value: Any) -> bool:
    def _lookup(root: BinTree, is_lt: Callable[[Any, Any], bool]) -> bool:
        nonlocal value
        match root:
            case None:
                return False
            case Node(root_v, l, r):
                if not is_lt(value, root_v):
                    if not is_lt(root_v, value):
                        return True

                    return _lookup(r, is_lt)

                return _lookup(l, is_lt)

    return _lookup(tree.tree, tree.comes_before)


# Returns a new BST with the removal of a value from the original BST
def delete(tree: BinarySearchTree, value: Any) -> BinarySearchTree:
    is_lt = tree.comes_before

    def _get_max(root: BinTree) -> Any:
        if not root:
            raise ValueError("Cant get max of empty root")
        if not root.right:
            return root.value
        return _get_max(root.right)

    def _delete_max(root: BinTree) -> BinTree:
        if not root:
            raise ValueError("Cant get max of empty root")
        if not root.right:
            return root.left
        return Node(root.value, root.left, _delete_max(root.right))

    def _delete_root(root: BinTree) -> BinTree:
        if not root:
            raise ValueError("Cant delete empty root")

        if not root.left:
            return root.right

        leftMax = _get_max(root.left)
        leftNode = _delete_max(root.left)
        return Node(leftMax, leftNode, root.right)

    def _find(root: BinTree) -> BinTree:
        nonlocal value
        match root:
            case None:
                return None
            case Node(root_v, l, r):
                if not is_lt(value, root_v):
                    if not is_lt(root_v, value):
                        return _delete_root(root)

                    return Node(root_v, l, _find(r))

                return Node(root_v, _find(l), r)

    return BinarySearchTree(tree.comes_before, _find(tree.tree))
