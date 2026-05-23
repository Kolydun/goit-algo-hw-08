"""
Завдання 2.
Функція find_sum_of_values повертає суму всіх значень (ключів) у двійковому
дереві пошуку (AVL-дерево). Використовується та сама реалізація AVL-дерева,
що й у task_1.py.

Алгоритм:
    sum(node) = node.key + sum(node.left) + sum(node.right)
    sum(None) = 0
"""

from task_1 import AVLNode, insert


def find_sum_of_values(root):
    """
    Повертає суму всіх ключів у BST / AVL-дереві.
    Реалізовано рекурсивним обходом дерева.
    Якщо дерево порожнє, повертає 0.
    """
    if root is None:
        return 0
    return root.key + find_sum_of_values(root.left) + find_sum_of_values(root.right)


if __name__ == "__main__":
    root = None
    keys = [10, 20, 30, 40, 50, 25, 5, 1, 15]

    for key in keys:
        root = insert(root, key)

    print("AVL-дерево:")
    print(root)

    total = find_sum_of_values(root)
    print(f"Сума всіх значень у дереві: {total}")
    print(f"(перевірка: {' + '.join(map(str, sorted(keys)))} = {sum(keys)})")

    empty_tree = None
    print(f"Сума значень у порожньому дереві: {find_sum_of_values(empty_tree)}")
