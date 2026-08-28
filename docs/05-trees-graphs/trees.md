# 树：先定义 DFS 的返回值

## 1. 树的基本语言

二叉树节点最多有左右两个孩子。常用概念：

- 根（root）：没有父节点。
- 叶子（leaf）：没有孩子。
- 深度（depth）：根到该节点的边数。
- 高度（height）：该节点到最深叶子的边数或节点数；面试前要约定口径。
- 子树（subtree）：某节点及其全部后代。

```python
class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ):
        self.val = val
        self.left = left
        self.right = right
```

## 2. DFS 的三种顺序

顺序看“处理根节点”的时机：

| 遍历 | 顺序 | 常见用途 |
|---|---|---|
| 前序 | 根 → 左 → 右 | 复制、序列化、路径向下传状态 |
| 中序 | 左 → 根 → 右 | BST 得到有序序列 |
| 后序 | 左 → 右 → 根 | 高度、子树聚合、删除、树形 DP |

```python
def preorder(node: TreeNode | None, output: list[int]) -> None:
    if node is None:
        return
    output.append(node.val)
    preorder(node.left, output)
    preorder(node.right, output)
```

递归 DFS 的时间 `O(n)`；栈空间 `O(h)`，`h` 为树高。平衡树 `h=O(log n)`，最坏链状树 `h=O(n)`。

## 3. 树题最重要的问题：函数语义是什么

### 最大深度

定义：`max_depth(node)` 返回“以 node 为根的子树最大节点深度”。

```python
def max_depth(node: TreeNode | None) -> int:
    if node is None:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))
```

一旦返回值语义清楚，转移几乎是树定义本身。

### 二叉树直径

经过当前节点的最长路径长度是“左子树高度 + 右子树高度”。但递归向父节点只能返回一条向下路径，所以需要：

- 返回值：当前子树高度；
- 全局/外部变量：见过的最大直径。

```python
def diameter_of_binary_tree(root: TreeNode | None) -> int:
    diameter = 0

    def height(node: TreeNode | None) -> int:
        nonlocal diameter
        if node is None:
            return 0
        left_height = height(node.left)
        right_height = height(node.right)
        diameter = max(diameter, left_height + right_height)
        return 1 + max(left_height, right_height)

    height(root)
    return diameter
```

常见误区是把直径直接返回给父节点；父节点无法同时延伸左右两条分支，否则路径会分叉。

## 4. BFS 层序遍历

```python
from collections import deque

def level_order(root: TreeNode | None) -> list[list[int]]:
    if root is None:
        return []

    result: list[list[int]] = []
    queue = deque([root])

    while queue:
        level: list[int] = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        result.append(level)
    return result
```

进入每层时先保存 `len(queue)`，它正好是当前层节点数；循环中新增的是下一层。

## 5. 路径问题：向下传还是向上返

- 从根到当前节点的累计和/路径：通常前序，参数向下传。
- 子树高度/是否平衡/最大贡献：通常后序，答案向上返。
- 需要所有根到叶路径：维护 path，递归后撤销，属于树上的回溯。

## 6. 二叉搜索树（BST）

BST 对每个节点满足：左子树值都小于节点，右子树值都大于节点（重复值规则需按题目）。

### 验证 BST：传递上下界

只比较节点与直接孩子不够；右子树深处的所有节点仍必须大于祖先。

```python
def is_valid_bst(root: TreeNode | None) -> bool:
    def valid(node, lower: float, upper: float) -> bool:
        if node is None:
            return True
        if not lower < node.val < upper:
            return False
        return valid(node.left, lower, node.val) and valid(
            node.right, node.val, upper
        )

    return valid(root, float("-inf"), float("inf"))
```

另一方法是中序遍历严格递增。

## 7. 最近公共祖先（LCA）

普通二叉树中，定义 DFS 返回“当前子树是否找到了 `p` 或 `q` 中的某个目标”。若左右分别返回非空，当前节点就是分叉点；若当前节点就是目标，也可向上返回自己。

BST 则利用顺序：两个目标都小于当前值就去左边，都大于就去右边，否则当前节点位于分叉处。

## 8. 迭代 DFS

显式栈避免递归深度问题。前序简单：

```python
def preorder_iterative(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    output: list[int] = []
    stack = [root]
    while stack:
        node = stack.pop()
        output.append(node.val)
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return output
```

因为栈后进先出，所以先压右、后压左，才能先处理左。

## 9. 代表题

- [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)
- [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)
- [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)
- [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)
- [236. Lowest Common Ancestor](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)
- [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/)
- [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)

## 10. 树题检查表

1. DFS 函数参数与返回值各表示什么？
2. 处理当前节点发生在递归前、中还是后？
3. 答案是否必须经过根？能否在任意子树内部？
4. 空节点返回什么才是组合公式的单位元？
5. 树可能退化成链吗？递归深度是否安全？
