from dataclasses import dataclass


EPSILON = "ε"
CONCAT = "CONCAT"
BINARY_OPERATORS = {"|", CONCAT}
UNARY_OPERATORS = {"*", "+", "?"}


@dataclass
class Node:
    value: str
    left: "Node | None" = None
    right: "Node | None" = None


class SyntaxTreeError(ValueError):
    pass


def clone_tree(node):
    if node is None:
        return None
    return Node(node.value, clone_tree(node.left), clone_tree(node.right))


def build_syntax_tree(postfix_tokens):
    stack = []
    steps = []

    for token in postfix_tokens:
        before = [node.value for node in stack]

        if token in BINARY_OPERATORS:
            if len(stack) < 2:
                raise SyntaxTreeError(f"El operador binario '{token}' no tiene suficientes operandos.")

            right = stack.pop()
            left = stack.pop()
            stack.append(Node(token, left, right))
            action = f"Se crea nodo binario '{token}' con dos operandos."
        elif token in UNARY_OPERATORS:
            if not stack:
                raise SyntaxTreeError(f"El operador unario '{token}' no tiene operando.")

            child = stack.pop()
            stack.append(Node(token, child))
            action = f"Se crea nodo unario '{token}' con el operando anterior."
        else:
            stack.append(Node(token))
            action = f"Se crea hoja para el simbolo '{token}'."

        steps.append(
            {
                "token": token,
                "stack_before": before,
                "action": action,
                "stack_after": [node.value for node in stack],
            }
        )

    if len(stack) != 1:
        raise SyntaxTreeError("La expresion no produjo un arbol sintactico unico.")

    return stack[0], steps


def simplify_extensions(node):
    if node is None:
        return None

    if node.value == "+":
        child = simplify_extensions(node.left)
        return Node(CONCAT, clone_tree(child), Node("*", clone_tree(child)))

    if node.value == "?":
        child = simplify_extensions(node.left)
        return Node("|", child, Node(EPSILON))

    if node.value == "*":
        return Node("*", simplify_extensions(node.left))

    if node.value in BINARY_OPERATORS:
        return Node(
            node.value,
            simplify_extensions(node.left),
            simplify_extensions(node.right),
        )

    return Node(node.value)


def tree_to_lines(node, prefix="", is_left=True):
    if node is None:
        return []

    connector = "└── " if is_left else "├── "
    lines = [prefix + connector + node.value]
    child_prefix = prefix + ("    " if is_left else "│   ")
    children = [child for child in (node.left, node.right) if child is not None]

    for index, child in enumerate(children):
        lines.extend(tree_to_lines(child, child_prefix, index == len(children) - 1))

    return lines
