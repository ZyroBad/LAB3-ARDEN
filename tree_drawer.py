import tkinter as tk


NODE_RADIUS = 24
LEVEL_HEIGHT = 115
HORIZONTAL_GAP = 95
TREE_TOP_PADDING = 85
TREE_BOTTOM_PADDING = 80


def _assign_positions(node, depth, next_x):
    if node is None:
        return next_x

    if node.left is None and node.right is None:
        node._x = next_x
        node._y = depth * LEVEL_HEIGHT + 60
        return next_x + HORIZONTAL_GAP

    next_x = _assign_positions(node.left, depth + 1, next_x)
    next_x = _assign_positions(node.right, depth + 1, next_x)

    children = [child for child in (node.left, node.right) if child is not None]
    node._x = sum(child._x for child in children) / len(children)
    node._y = depth * LEVEL_HEIGHT + 60
    return next_x


def _tree_depth(node):
    if node is None:
        return 0
    return 1 + max(_tree_depth(node.left), _tree_depth(node.right))


def _draw_node(canvas, node, offset_x, offset_y):
    if node is None:
        return

    x = node._x + offset_x
    y = node._y + offset_y

    for child in (node.left, node.right):
        if child is not None:
            child_x = child._x + offset_x
            child_y = child._y + offset_y
            canvas.create_line(x, y + NODE_RADIUS, child_x, child_y - NODE_RADIUS, width=2)
            _draw_node(canvas, child, offset_x, offset_y)

    canvas.create_oval(
        x - NODE_RADIUS,
        y - NODE_RADIUS,
        x + NODE_RADIUS,
        y + NODE_RADIUS,
        fill="#f7fbff",
        outline="#1f4f82",
        width=2,
    )
    canvas.create_text(x, y, text=node.value, font=("Arial", 10, "bold"))


def draw_trees(tree_items):
    if not tree_items:
        return

    root = tk.Tk()
    root.title("Arboles sintacticos - Problema 1")

    canvas = tk.Canvas(root, width=1400, height=850, bg="white")
    scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    current_y = 20

    for expression_number, expression, tree in tree_items:
        _assign_positions(tree, 0, 60)
        tree_height = _tree_depth(tree) * LEVEL_HEIGHT

        canvas.create_text(
            20,
            current_y,
            text=f"Expresion {expression_number}: {expression}",
            anchor="nw",
            font=("Arial", 14, "bold"),
        )

        _draw_node(canvas, tree, 0, current_y + TREE_TOP_PADDING)
        current_y += tree_height + TREE_TOP_PADDING + TREE_BOTTOM_PADDING

    canvas.configure(scrollregion=(0, 0, 1800, current_y + 100))
    root.mainloop()
