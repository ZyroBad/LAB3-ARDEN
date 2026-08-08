# Laboratorio 3 - Problema 1

## Descripcion

Este programa convierte expresiones regulares de infix a postfix usando Shunting Yard y luego construye el arbol sintactico correspondiente.

La ejecucion completa se muestra en consola y se guarda en `output.txt`.

## Expresiones de entrada

El archivo `input.txt` contiene:

```text
(a*|b*)+
((ε|a)|b*)*
(a|b)*abb(a|b)*
0?(1?)?0*
```

## Requisitos implementados

- Lectura dinamica desde `input.txt`.
- Procesamiento de cada linea como una expresion regular independiente.
- Conversion de infix a postfix con Shunting Yard.
- Construccion de objetos `Node` para cada nodo del arbol sintactico.
- Simplificacion de extensiones:
  - `A+ = A CONCAT A*`
  - `A? = (A | ε)`
- Dibujo del arbol sintactico en pantalla usando `tkinter`.
- Escritura de la salida completa en `output.txt`.

## Estructura de archivos

```text
LAB3-ARDEN/
├── main.py
├── regex_converter.py
├── syntax_tree.py
├── tree_drawer.py
├── stack.py
├── input.txt
├── output.txt
├── README.md
└── .gitignore
```

## Ejecucion

Para ejecutar el programa y abrir la ventana grafica:

```bash
python main.py
```

Para ejecutar solamente en consola, sin abrir ventana:

```bash
python main.py --no-gui
```

## Funcionamiento general

1. `main.py` lee cada expresion desde `input.txt`.
2. `regex_converter.py` tokeniza la expresion e inserta concatenacion explicita con `CONCAT`.
3. Se aplica Shunting Yard para generar la expresion postfix.
4. `syntax_tree.py` construye el arbol sintactico desde la expresion postfix.
5. Se simplifican los operadores `+` y `?`.
6. `tree_drawer.py` dibuja los arboles en pantalla con `tkinter`.
7. La salida textual queda guardada en `output.txt`.

## Aclaracion sobre branches

Esta branch `problema-1` contiene unicamente la solucion del Problema 1. La informacion general del laboratorio esta en `main` y el Problema 2 debe trabajarse en la branch `problema-2`.
