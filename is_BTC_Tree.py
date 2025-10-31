def is_bst(tree):
    """
    Проверяет, является ли дерево бинарным деревом поиска
    Использует DFS с явным стеком
    """
    if not tree:
        return False

    stack = []
    current_idx = 0
    prev_value = float('-inf')

    while stack or current_idx != -1:
        # Идем до самого левого узла
        while current_idx != -1:
            stack.append(current_idx)
            value, left_idx, right_idx = tree[current_idx]
            current_idx = left_idx

        # Обрабатываем узел
        current_idx = stack.pop()
        value, left_idx, right_idx = tree[current_idx]

        # Проверяем порядок (в BST обход in-order должен быть отсортирован)
        if value <= prev_value:
            return False
        prev_value = value

        # Переходим к правому поддереву
        current_idx = right_idx

    return True


def main():

    # Чтение входных данных из файла
    with open('input.txt', 'r', encoding='utf-8') as f:
        data = f.read().strip().split()

    if not data:
        with open('output.txt', 'w', encoding='utf-8') as f:
            f.write("False")
        return

    n = int(data[0])
    tree = []

    # Построение дерева из входных данных
    index = 1
    for i in range(n):
        value = int(data[index])
        left = int(data[index + 1])
        right = int(data[index + 2])
        tree.append((value, left, right))
        index += 3

    # Проверка, является ли дерево BST
    result = "TRUE" if is_bst(tree) else "FALSE"

    # Запись результата в файл
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write(result)

    print(f"{result}")


main()