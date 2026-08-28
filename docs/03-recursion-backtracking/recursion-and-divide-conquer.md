# 递归与分治

## 1. 递归是什么

递归函数通过调用自己解决规模更小的同类问题。每次调用都会在调用栈中保存：参数、局部变量、返回地址和当前执行位置。

一个正确递归必须有：

1. **函数语义**：这个函数承诺返回什么？
2. **Base case（基本情况）**：最小问题直接返回什么？
3. **规模缩小**：递归调用必须更接近基本情况。
4. **组合方式**：如何用子问题答案构造当前答案？

### 阶乘

```python
def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

函数语义：`factorial(n)` 返回非负整数 `n` 的阶乘。不要在每一层重新思考整个展开过程；先信任规模更小的调用满足这个语义，再组合。

## 2. 调用栈如何展开

调用 `factorial(4)`：

```text
factorial(4)
  等待 factorial(3)
    等待 factorial(2)
      等待 factorial(1) = 1
    返回 2 × 1 = 2
  返回 3 × 2 = 6
返回 4 × 6 = 24
```

向下调用叫“递”，得到基本答案后逐层返回叫“归”。

## 3. 递归与迭代

很多递归可用显式栈改写：

- 递归更贴近树形定义，代码简洁。
- 迭代避免 Python 递归深度限制，并让栈内容更可控。

两者通常时间复杂度相同；递归调用栈不是免费空间。

## 4. 分治（Divide and Conquer）

分治把原问题拆为若干较独立的子问题，分别解决，再合并：

```text
divide → conquer subproblems → combine
```

典型例子：

- 归并排序：左右半边分别排序，再合并有序序列。
- 快速排序：按 pivot 分区，再排序两侧。
- 二叉树：左右子树天然是更小的同类问题。

### 分治与动态规划的区别

| 特征 | 分治 | 动态规划 |
|---|---|---|
| 子问题关系 | 通常相互独立 | 常有重叠 |
| 是否缓存 | 通常不需要 | 常需要 memo/table |
| 代表 | 归并排序 | Fibonacci、背包 |

如果分治递归反复求同一个子问题，加入缓存后往往就成为 top-down DP。

## 5. 递归正确性：结构归纳

证明思路类似数学归纳：

1. 基本情况正确。
2. 假设所有更小输入的递归结果正确。
3. 证明组合操作会得到当前输入的正确结果。

以归并排序为例：长度 0 或 1 已有序；假设左右递归排序正确，线性 merge 每次取剩余最小元素，因此合并结果有序且不漏元素。

## 6. 常见错误

- 没有 base case，或 base case 永远到不了。
- 递归输入没有严格缩小。
- 在递归前后修改共享对象，却没有恢复。
- 混淆“返回值”和“全局副作用”。
- 每层进行昂贵切片，使实际复杂度或空间高于预期。

## 7. 代表题

- [50. Pow(x, n)](https://leetcode.com/problems/powx-n/)：规模折半。
- [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)
- [108. Convert Sorted Array to BST](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/)
- [241. Different Ways to Add Parentheses](https://leetcode.com/problems/different-ways-to-add-parentheses/)
- [912. Sort an Array](https://leetcode.com/problems/sort-an-array/)
