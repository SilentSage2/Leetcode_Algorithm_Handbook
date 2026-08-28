# 链表、栈、队列与堆

这些结构的关键不是名字，而是它们允许以什么顺序访问数据。

## 1. 链表（Linked List）

单链表节点保存一个值和下一个节点的引用：

```python
class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next
```

链表按位置访问需要从头走，时间 `O(n)`；如果已经拿到前驱节点，插入和删除可以是 `O(1)`。

### 反转链表：三个指针

```python
def reverse_list(head: ListNode | None) -> ListNode | None:
    previous = None
    current = head

    while current is not None:
        next_node = current.next  # 先保存，否则改指针后会丢失后半段
        current.next = previous
        previous = current
        current = next_node

    return previous
```

不变量：`previous` 是已经反转好的前半段头节点，`current` 是尚未处理的后半段头节点。

### Dummy node（虚拟头节点）

当删除或拼接操作可能改变头节点时，在真实头前加一个虚拟节点：

```python
dummy = ListNode(0, head)
```

这样“删除头节点”和“删除中间节点”使用同一逻辑，最后返回 `dummy.next`。Dummy node 的价值是消除特殊分支。

### 快慢指针

- 找中点：`slow` 每次一步，`fast` 每次两步。
- 判断环：若有环，快慢指针最终相遇。
- 找倒数第 `k` 个：先让 `fast` 领先 `k` 步，再同步移动。

## 2. 栈（Stack）：后进先出

Python 用 list 尾部实现栈：

```python
stack.append(value)  # push, O(1) 摊还
value = stack.pop()  # pop, O(1)
```

栈适合：

- 括号匹配；
- 撤销最近操作；
- 模拟递归 DFS；
- 表达式求值；
- 单调栈寻找“下一个更大/更小元素”。

### 有效括号

```python
def is_valid_parentheses(text: str) -> bool:
    matching = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []

    for char in text:
        if char not in matching:
            stack.append(char)
        elif not stack or stack.pop() != matching[char]:
            return False
    return not stack
```

## 3. 队列（Queue）：先进先出

BFS 需要按发现顺序逐层处理节点。使用 `deque`：

```python
from collections import deque

queue = deque([start])
while queue:
    node = queue.popleft()
    for neighbor in neighbors(node):
        queue.append(neighbor)
```

不要使用 `list.pop(0)`，它是 `O(n)`。

## 4. 堆（Heap）：动态取得极值

堆不是完整排序。它只保证根节点是最小值（最小堆），插入和弹出为 `O(log n)`，查看根为 `O(1)`。

Python `heapq` 是最小堆：

```python
import heapq

heap: list[int] = []
heapq.heappush(heap, 3)
smallest = heapq.heappop(heap)
```

最大堆常用负数模拟：压入 `-value`，弹出后再取负。

### 第 `k` 大元素：维护大小为 `k` 的最小堆

```python
import heapq

def kth_largest(nums: list[int], k: int) -> int:
    heap: list[int] = []
    for value in nums:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
```

不变量：扫描到任意位置时，堆中保存目前见过的最大 `k` 个数；其中最小者就是第 `k` 大候选。

- 时间：`O(n log k)`。
- 空间：`O(k)`。

### 堆适用信号

- 数据持续到来，不能一次排序；
- 反复取当前最大/最小；
- Top K；
- 多路有序序列合并；
- 带权图最短路中的下一个最近节点。

如果只需要一次性排序全部数据，直接 `sorted` 往往更简单。

## 5. 代表题

- [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)
- [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)
- [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
- [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)
- [155. Min Stack](https://leetcode.com/problems/min-stack/)
- [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)
- [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)

## 6. 选择表

| 需要的操作 | 首选结构 |
|---|---|
| 最近加入的元素先处理 | 栈 |
| 最早加入的元素先处理 | 队列 |
| 反复取极值 | 堆 |
| 已知节点处快速插删 | 链表 |
| 按下标快速访问 | 数组 |
