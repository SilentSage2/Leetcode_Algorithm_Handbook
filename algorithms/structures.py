"""二叉树与 Trie 参考实现。"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class TreeNode:
    val: int = 0
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


def max_depth(root: Optional[TreeNode]) -> int:
    """返回以 root 为根的最大节点深度。"""
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    """返回任意两节点间最长路径的边数。"""
    diameter = 0

    def height(node: Optional[TreeNode]) -> int:
        nonlocal diameter
        if node is None:
            return 0
        left_height = height(node.left)
        right_height = height(node.right)
        diameter = max(diameter, left_height + right_height)
        return 1 + max(left_height, right_height)

    height(root)
    return diameter


def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """按层返回二叉树节点值。"""
    if root is None:
        return []

    answer = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        answer.append(level)
    return answer


def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """按严格大小关系验证二叉搜索树。"""
    def valid(node: Optional[TreeNode], lower: float, upper: float) -> bool:
        if node is None:
            return True
        if not lower < node.val < upper:
            return False
        return valid(node.left, lower, node.val) and valid(
            node.right, node.val, upper
        )

    return valid(root, float("-inf"), float("inf"))


class _TrieNode:
    def __init__(self) -> None:
        self.children: Dict[str, "_TrieNode"] = {}
        self.is_word = False


class Trie:
    """支持完整单词与前缀查询的前缀树。"""

    def __init__(self) -> None:
        self.root = _TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            node = node.children.setdefault(char, _TrieNode())
        node.is_word = True

    def _find(self, text: str) -> Optional[_TrieNode]:
        node = self.root
        for char in text:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.is_word

    def starts_with(self, prefix: str) -> bool:
        return self._find(prefix) is not None
