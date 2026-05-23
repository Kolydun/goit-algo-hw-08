"""
Завдання 1.
Функція find_min_value повертає найменше значення у двійковому дереві пошуку
(AVL-дерево). У BST/AVL найменше значення завжди знаходиться у самому
лівому вузлі, тому достатньо спускатися по лівих нащадках до кінця.
"""


class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

    def __str__(self, level=0, prefix="Root: "):
        ret = "\t" * level + prefix + str(self.key) + "\n"
        if self.left is not None:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right is not None:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret


def get_height(node):
    if not node:
        return 0
    return node.height


def get_balance(node):
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)


def left_rotate(z):
    y = z.right
    T2 = y.left

    y.left = z
    z.right = T2

    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y


def right_rotate(y):
    x = y.left
    T3 = x.right

    x.right = y
    y.left = T3

    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x


def insert(root, key):
    if not root:
        return AVLNode(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))

    balance = get_balance(root)

    if balance > 1 and key < root.left.key:
        return right_rotate(root)

    if balance < -1 and key > root.right.key:
        return left_rotate(root)

    if balance > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    if balance < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def find_min_value(root):
    """
    Повертає найменше значення (ключ) у двійковому дереві пошуку / AVL-дереві.
    Найменший елемент — це найлівіший вузол дерева.
    Якщо дерево порожнє, повертає None.
    """
    if root is None:
        return None

    current = root
    while current.left is not None:
        current = current.left
    return current.key


if __name__ == "__main__":
    root = None
    keys = [10, 20, 30, 40, 50, 25, 5, 1, 15]

    for key in keys:
        root = insert(root, key)

    print("AVL-дерево:")
    print(root)

    min_value = find_min_value(root)
    print(f"Найменше значення в дереві: {min_value}")

    empty_tree = None
    print(f"Найменше значення у порожньому дереві: {find_min_value(empty_tree)}")
