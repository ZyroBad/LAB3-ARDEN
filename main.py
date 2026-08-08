import argparse
import sys

from regex_converter import RegexConversionError, infix_to_postfix
from syntax_tree import SyntaxTreeError, build_syntax_tree, simplify_extensions, tree_to_lines
from tree_drawer import draw_trees


INPUT_FILE = "input.txt"
OUTPUT_FILE = "output.txt"
SEPARATOR = "=" * 70


def format_list(items):
    if not items:
        return "[]"
    return "[" + ", ".join(items) + "]"


def format_expression(expression_number, expression):
    lines = [
        SEPARATOR,
        f"EXPRESION {expression_number}",
        f"Infix: {expression}",
        "",
    ]

    conversion = infix_to_postfix(expression)
    tree, tree_steps = build_syntax_tree(conversion["postfix"])
    simplified_tree = simplify_extensions(tree)

    lines.extend(
        [
            f"Tokens: {format_list(conversion['raw_tokens'])}",
            f"Tokens con concatenacion explicita: {format_list(conversion['tokens_with_concat'])}",
            f"Postfix: {' '.join(conversion['postfix'])}",
            "",
            "PASOS DE SHUNTING YARD",
        ]
    )

    for index, step in enumerate(conversion["steps"], start=1):
        lines.extend(
            [
                f"Paso {index}",
                f"Token: {step['token']}",
                f"Pila antes: {format_list(step['stack_before'])}",
                f"Salida antes: {format_list(step['output_before'])}",
                f"Accion: {step['action']}",
                f"Pila despues: {format_list(step['stack_after'])}",
                f"Salida despues: {format_list(step['output_after'])}",
                "",
            ]
        )

    lines.append("PASOS DE CONSTRUCCION DEL ARBOL")

    for index, step in enumerate(tree_steps, start=1):
        lines.extend(
            [
                f"Paso {index}",
                f"Token: {step['token']}",
                f"Pila antes: {format_list(step['stack_before'])}",
                f"Accion: {step['action']}",
                f"Pila despues: {format_list(step['stack_after'])}",
                "",
            ]
        )

    lines.extend(
        [
            "ARBOL SINTACTICO SIMPLIFICADO",
            "Simplificaciones aplicadas: A+ = A CONCAT A* y A? = (A | epsilon).",
            *tree_to_lines(simplified_tree),
            "",
            "RESULTADO: ARBOL SINTACTICO GENERADO",
            SEPARATOR,
            "",
        ]
    )

    return "\n".join(lines), simplified_tree


def read_expressions(file_path):
    with open(file_path, "r", encoding="utf-8") as input_file:
        return [line.rstrip("\n") for line in input_file if line.strip()]


def write_output(file_path, content):
    with open(file_path, "w", encoding="utf-8") as output_file:
        output_file.write(content)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser()
    parser.add_argument("--no-gui", action="store_true", help="No abrir la ventana grafica de arboles.")
    args = parser.parse_args()

    try:
        expressions = read_expressions(INPUT_FILE)
    except FileNotFoundError:
        message = f"Error: no se encontro el archivo {INPUT_FILE}."
        print(message)
        write_output(OUTPUT_FILE, message + "\n")
        return
    except OSError as error:
        message = f"Error al leer {INPUT_FILE}: {error}"
        print(message)
        write_output(OUTPUT_FILE, message + "\n")
        return

    output_blocks = []
    drawable_trees = []

    for expression_number, expression in enumerate(expressions, start=1):
        try:
            block, tree = format_expression(expression_number, expression)
            drawable_trees.append((expression_number, expression, tree))
        except (RegexConversionError, SyntaxTreeError) as error:
            block = "\n".join(
                [
                    SEPARATOR,
                    f"EXPRESION {expression_number}",
                    f"Infix: {expression}",
                    "",
                    "RESULTADO: ERROR",
                    f"ERROR: {error}",
                    SEPARATOR,
                    "",
                ]
            )

        output_blocks.append(block)

    output = "\n".join(output_blocks)
    print(output, end="")
    write_output(OUTPUT_FILE, output)

    if not args.no_gui:
        draw_trees(drawable_trees)


if __name__ == "__main__":
    main()
