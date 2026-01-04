# Tree Traversal Notes

## Overview
Tree traversal is the process of visiting each node in a tree data structure exactly once. There are two main approaches: **Depth-First Search (DFS)** and **Breadth-First Search (BFS)**.

---

## Depth-First Search (DFS)

DFS explores as far as possible along each branch before backtracking. There are three types:

### 1. Preorder Traversal (Root → Left → Right)
- Visit the **root** first, then left subtree, then right subtree
- Use case: Creating a copy of the tree, prefix expression evaluation
- Implementation: Can use recursion or stack

```python
def preorder(root):
    if not root:
        return
    visit(root.val)      # Process root first
    preorder(root.left)  # Then left subtree
    preorder(root.right) # Then right subtree
```

### 2. Inorder Traversal (Left → Root → Right)
- Visit left subtree, then **root**, then right subtree
- Use case: Returns nodes in sorted order for BST
- Implementation: Can use recursion or stack

```python
def inorder(root):
    if not root:
        return
    inorder(root.left)   # Left subtree first
    visit(root.val)      # Process root
    inorder(root.right)  # Then right subtree
```

### 3. Postorder Traversal (Left → Right → Root)
- Visit left subtree, then right subtree, then **root**
- Use case: Deleting a tree, postfix expression evaluation

```python
def postorder(root):
    if not root:
        return
    postorder(root.left)  # Left subtree first
    postorder(root.right) # Then right subtree
    visit(root.val)       # Process root last
```

---

## Breadth-First Search (BFS) / Level Order Traversal

BFS visits nodes level by level, from left to right. Uses a **queue** data structure.

```python
def levelOrder(root):
    if not root:
        return
    queue = [root]
    while queue:
        for _ in range(len(queue)):
            node = queue.pop(0)
            visit(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
```

- Use case: Finding shortest path, level-by-level processing, finding max depth

---

## Key Patterns from Problems

### Max Depth of Binary Tree (#104)
- Can be solved with **BFS** (level order) - count the number of levels
- Can also be solved with **DFS** recursively: `max(depth(left), depth(right)) + 1`
- BFS approach processes all nodes at each level before moving to next level

### Preorder Traversal (#144)
- Root is always visited **first**
- Useful when you need to explore roots before leaves

### Inorder Traversal (#94)
- For **Binary Search Trees**, inorder gives nodes in ascending sorted order
- Root is visited **between** left and right children

---

## Implementation Tips

| Approach | Data Structure | When to Use |
|----------|---------------|-------------|
| DFS Recursive | Call Stack | Simple, clean code |
| DFS Iterative | Explicit Stack | Avoid stack overflow for deep trees |
| BFS | Queue | Level-by-level processing |

### Time & Space Complexity
- **Time**: O(n) - visit each node once
- **Space**:
  - DFS: O(h) where h = height (O(log n) balanced, O(n) worst case)
  - BFS: O(w) where w = max width of tree

---

## Common Mistakes to Avoid
1. Forgetting the base case (`if not root: return`)
2. Using `pop(0)` on a list for BFS is O(n) - use `collections.deque` for O(1)
3. Confusing preorder, inorder, and postorder order of operations
